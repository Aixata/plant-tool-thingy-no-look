#!/usr/bin/env python3
import struct, zipfile, os, sys, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import libsurgery
from strip_play_ids import strip_manifest

_ap=argparse.ArgumentParser()
_ap.add_argument('--work', default=os.environ.get('WORK','work'))
_ap.add_argument('--arm64', default=os.environ.get('ARM64_APK','com.Avenza.config.arm64_v8a.apk'))
_args=_ap.parse_args()
WORK=_args.work
SRC=_args.arm64
OUT=f'{WORK}/pairip/com.Avenza.config.arm64_v8a.final.apk'
SEG_VA=0x256c000
SEG_FILE_OFF=0x2558000
SEG_SIZE=0x4000
PDF_BLOCK_VA=0xf4fb40
PDF_BLOCK_END=0xf5c2f0

def u16(d,o): return struct.unpack_from('<H',d,o)[0]
def u32(d,o): return struct.unpack_from('<I',d,o)[0]
def u64(d,o): return struct.unpack_from('<Q',d,o)[0]

def parse_phdrs(data):
    phoff=u64(data,0x20); entsz=u16(data,0x36); num=u16(data,0x38)
    ph=[]
    for i in range(num):
        off=phoff+i*entsz
        p_type,p_flags=struct.unpack_from('<II',data,off)
        p_offset,p_vaddr,p_paddr,p_filesz,p_memsz,p_align=struct.unpack_from('<QQQQQQ',data,off+8)
        ph.append(dict(off=off,type=p_type,flags=p_flags,offset=p_offset,vaddr=p_vaddr,paddr=p_paddr,filesz=p_filesz,memsz=p_memsz,align=p_align))
    return ph

def find_dynamic(data):
    ph=parse_phdrs(data)
    dyn=next(p for p in ph if p['type']==2)
    entries=[]
    for j in range(dyn['filesz']//16):
        t,v=struct.unpack_from('<QQ',data,dyn['offset']+j*16)
        if t==0: break
        entries.append((t,v))
    return dyn,entries,ph

def write_dynamic(data,dyn,entries):
    slots=dyn['filesz']//16
    assert len(entries)+1<=slots, (len(entries),slots)
    out=b''.join(struct.pack('<QQ',t,v) for t,v in entries)+b'\0'*(16*(slots-len(entries)))
    data[dyn['offset']:dyn['offset']+dyn['filesz']]=out

def vaddr_to_offset(ph,v):
    for p in ph:
        if p['type']==1 and p['vaddr']<=v<p['vaddr']+p['memsz']:
            return p['offset']+(v-p['vaddr'])
    raise ValueError(hex(v))

def parse_reloc_targets(data):
    _,_,secs = None,None,None
    e_shoff=u64(data,0x28); shentsize=u16(data,0x3a); shnum=u16(data,0x3c); shstrndx=u16(data,0x3e)
    shs=[]
    for i in range(shnum):
        o=e_shoff+i*shentsize
        nm,typ,flags,addr,off,size,link,info,align,entsize=struct.unpack_from('<IIQQQQIIQQ',data,o)
        shs.append(dict(nm=nm,type=typ,addr=addr,off=off,size=size))
    shstr=shs[shstrndx]; sdata=data[shstr['off']:shstr['off']+shstr['size']]
    def cstr(buf,o):
        e=buf.find(b'\0',o); return buf[o:e].decode('utf-8','replace')
    for sh in shs: sh['name']=cstr(sdata,sh['nm'])
    secs={sh['name']:sh for sh in shs}
    targets=set()
    for name in ['.rela.dyn','.rela.plt']:
        sec=secs.get(name)
        if not sec: continue
        for i in range(sec['size']//24):
            r_off,r_info,r_add=struct.unpack_from('<QQq',data,sec['off']+i*24)
            width=16 if (r_info & 0xffffffff)==0x407 else 8
            for k in range(width): targets.add(r_off+k)
    return targets

def copy_decrypted_data(data, orig, memdata, ranges=None):
    ph=parse_phdrs(data)
    if ranges is not None:
        for va0,va1 in ranges:
            fo0=vaddr_to_offset(ph,va0)
            fo1=vaddr_to_offset(ph,va1-1)+1
            assert fo1-fo0==va1-va0
            data[fo0:fo1]=memdata[va0:va1]
        return
    rel=parse_reloc_targets(orig)
    for p in ph:
        if p['type']!=1: continue
        va_end=p['vaddr']+p['filesz']
        for va in range(p['vaddr'],va_end):
            if va in rel: continue
            fo=p['offset']+(va-p['vaddr'])
            if memdata[va]!=orig[fo]:
                data[fo]=memdata[va]

def zero_emutls_indices(data, blocks):
    ph=parse_phdrs(data)
    for va in blocks:
        fo=vaddr_to_offset(ph,va+0x10)
        struct.pack_into('<Q',data,fo,0)

def find_dynsym(data,name):
    e_shoff=u64(data,0x28); shentsize=u16(data,0x3a); shnum=u16(data,0x3c); shstrndx=u16(data,0x3e)
    shs=[]
    for i in range(shnum):
        o=e_shoff+i*shentsize
        nm,typ,flags,addr,off,size,link,info,align,entsize=struct.unpack_from('<IIQQQQIIQQ',data,o)
        shs.append(dict(nm=nm,type=typ,addr=addr,off=off,size=size,link=link,entsize=entsize))
    shstr=shs[shstrndx]
    sdata=data[shstr['off']:shstr['off']+shstr['size']]
    def cstr(buf,o):
        e=buf.find(b'\0',o); return buf[o:e].decode('utf-8','replace')
    for s in shs: s['name']=cstr(sdata,s['nm'])
    secs={s['name']:s for s in shs}
    ds=secs['.dynsym']; dstr=secs['.dynstr']
    strd=data[dstr['off']:dstr['off']+dstr['size']]
    for i in range(ds['size']//24):
        o=ds['off']+i*24
        st_name,st_info,st_other,st_shndx,st_value,st_size=struct.unpack_from('<IBBHQQ',data,o)
        if st_name and cstr(strd,st_name)==name:
            return dict(value=st_value,size=st_size,shndx=st_shndx)
    return None

def orig_init_tags(data):
    dyn,entries,ph=find_dynamic(data)
    d={t:v for t,v in entries}
    return d.get(25),d.get(27)

def patch_one(name,orig,kind):
    orig=bytes(orig)
    ia,ias=orig_init_tags(bytearray(orig))
    p,reason=libsurgery.patch_single_lib(bytearray(orig))
    if p is None:
        print('skip',name,reason); return orig
    data=bytearray(p)
    dyn,entries,ph=find_dynamic(data)
    have={t for t,v in entries}
    add=[]
    if kind=='pdfmaps':
        add.append((12,SEG_VA))
    if 25 not in have: add.append((25,ia))
    if 27 not in have: add.append((27,ias))
    entries=list(entries)+add
    write_dynamic(data,dyn,entries)
    if kind=='pdfmaps':
        mem=open(f'{WORK}/mem_pdfmaps.bin','rb').read()
        copy_decrypted_data(data,orig,mem,[(PDF_BLOCK_VA,PDF_BLOCK_END),(0x24a7730,0x24b3ee0)])
        ph=parse_phdrs(data)
        found=None
        for p in ph:
            if p['type']==0 and p['vaddr']==SEG_VA:
                found=p; break
        assert found, 'extra PT_LOAD header not found'
        struct.pack_into('<IIQQQQQQ',data,found['off'],1,5,SEG_FILE_OFF,SEG_VA,SEG_VA,SEG_SIZE,SEG_SIZE,0x4000)
        blob=open(f'{WORK}/pairip/gotfix.bin','rb').read()
        assert len(blob)<=SEG_SIZE
        data[SEG_FILE_OFF:SEG_FILE_OFF+SEG_SIZE]=blob+b'\0'*(SEG_SIZE-len(blob))
        print('copied decrypted pdfmaps data blocks')
    elif kind=='reactnative':
        mem=open(f'{WORK}/mem_libreactnative.bin','rb').read()
        copy_decrypted_data(data,orig,mem,None)
        zero_emutls_indices(data,[0x599d58,0x599d78,0x599e20,0x599e40,0x599e70,0x599ea0,0x599ee0,0x599f00,0x59a0c0,0x59a0f0,0x59a110])
        sym=find_dynsym(orig,'JNI_OnLoad')
        assert sym is not None
        weak=find_dynsym(orig,'JNI_OnLoad_Weak')
        size=weak['size'] if weak and weak['size'] else 16
        ph=parse_phdrs(orig)
        fo=vaddr_to_offset(ph,sym['value'])
        data[fo:fo+size]=orig[fo:fo+size]
        print('restored RN JNI_OnLoad',hex(sym['value']),size)
    elif kind=='hermes':
        mem=open(f'{WORK}/mem_libhermes.bin','rb').read()
        copy_decrypted_data(data,orig,mem,None)
        zero_emutls_indices(data,[0x20f588])
    print('patched',name,'libsurgery reason',reason,'dyn entries',len(entries))
    return bytes(data)

patched={}
with zipfile.ZipFile(SRC) as z:
    for n in ['lib/arm64-v8a/libpdfmaps.so','lib/arm64-v8a/libhermes.so','lib/arm64-v8a/libreactnative.so']:
        orig=z.read(n)
        kind='pdfmaps' if 'pdfmaps' in n else ('reactnative' if 'reactnative' in n else 'hermes')
        patched[n]=patch_one(n,orig,kind)
    os.makedirs(os.path.dirname(OUT),exist_ok=True)
    with zipfile.ZipFile(OUT,'w') as zo:
        for item in z.infolist():
            if item.filename=='lib/arm64-v8a/libpairipcore.so':
                continue
            if item.filename == 'AndroidManifest.xml':
                data = z.read(item.filename)
                data, removed = strip_manifest(data)
                if removed:
                    print('stripped manifest entries:', ', '.join(removed))
            else:
                data=patched.get(item.filename)
                if data is None: data=z.read(item.filename)
            zo.writestr(item,data)
print('wrote',OUT,os.path.getsize(OUT))
