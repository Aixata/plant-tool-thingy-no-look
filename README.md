### usage

req: android 11+ (arm64)

1. download apk from [releases](https://github.com/Aixata/plant-tool-thingy-no-look/releases/latest)
2. allow installs from unknown sources, install, and open, it installs alongside the official app

### build from source

1. get official avenza maps 5.8 splits (base, arm64_v8a, en, xxhdpi, versioncode 251)
2. run `RePairip-v2.9.20.jar` on the base
3. decode the RePairip output with `apktool_3.0.3.jar`
4. run `patch_smali.py <tree>`
5. install and launch the official app, open the library, then open the store screen to load in `libhermes.so` and `libreactnative.so`
6. with root adbd (`adb root`), run `dump_mem.py --arm64 <arm64 split>` to create `work/mem_pdfmaps.bin`, `work/mem_libhermes.bin` and `work/mem_libreactnative.bin`
7. run `assemble_gotfix.sh work/pairip/gotfix.bin` to assemble `gotfix.s`
8. run `build_final_libs.py --arm64 <arm64 split>`
9. apply the edits in `rename.txt` (if installing alongside official) and strip play ids from the other splits with `strip_play_ids.py <in.apk> <out.apk>` (optional, precaution)
10. rebuild the base with official resources, sign the `work/pairip/com.Avenza.config.arm64_v8a.final.apk` output and the other splits with the same key, merge with `APKEditor-1.4.9.jar`, and install

### api tested

- api 30 (android 11)
- api 31 (android 12)
- api 32 (android 12l)
- api 34 (android 14)
- api 35 (android 15)
- api 36 (android 16)
- api 37 (android 17)

### credits

- [ispointer/repairip](https://github.com/ispointer/repairip) (`RePairip-v2.9.20.jar`)
- [reandroid/apkeditor](https://github.com/reandroid/apkeditor) (`APKEditor-1.4.9.jar`)
- [ibotpeaches/apktool](https://github.com/ibotpeaches/apktool) (`apktool_3.0.3.jar`)
- [google/smali](https://github.com/google/smali)
- [skylot/jadx](https://github.com/skylot/jadx)
