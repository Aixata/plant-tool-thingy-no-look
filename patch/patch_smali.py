#!/usr/bin/env python3
import os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APK_ROOT', '5.8')


def replace_method(path, signature, body):
    full = os.path.join(ROOT, path)
    s = open(full).read()
    lines = s.splitlines(keepends=True)
    start = None
    for i, line in enumerate(lines):
        if line.startswith('.method') and signature in line:
            start = i
            break
    if start is None:
        raise SystemExit(f'NOT FOUND: {signature} in {path}')
    end = None
    for j in range(start, len(lines)):
        if lines[j].startswith('.end method'):
            end = j
            break
    if end is None:
        raise SystemExit(f'NO END: {signature}')
    header = lines[start].rstrip('\n')
    new = [header + '\n'] + [b + '\n' for b in body] + ['.end method\n']
    lines[start:end + 1] = new
    open(full, 'w').write(''.join(lines))
    print('patched', path, signature)


TRUE_BODY = ['    .locals 1', '', '    const/4 v0, 0x1', '', '    return v0']
NEG1_BODY = ['    .locals 1', '', '    const/4 v0, -1', '', '    return v0']
PRO_BODY = [
    '    .locals 1', '',
    '    sget-object v0, Lcom/avenza/licensing/generated/License;->PRO:Lcom/avenza/licensing/generated/License;', '',
    '    return-object v0',
]
EXPIRY_BODY = ['    .locals 2', '', '    const-wide v0, 0xf4865700L', '', '    return-wide v0']
EXACT_PRO_BODY = [
    '    .locals 1', '',
    '    sget-object v0, Lcom/avenza/licensing/generated/License;->PRO:Lcom/avenza/licensing/generated/License;', '',
    '    if-ne p1, v0, :cond_0', '',
    '    const/4 v0, 0x1', '',
    '    return v0', '',
    '    :cond_0',
    '    const/4 v0, 0x0', '',
    '    return v0',
]

CPP = 'smali/com/avenza/licensing/generated/Licensing$CppProxy.smali'
for sig in [
    'getAllowGlobalGeofences()Z',
    'getAllowMapGeofences()Z',
    'notificationExpirationDisabled()Z',
]:
    replace_method(CPP, sig, TRUE_BODY)
replace_method(CPP, 'hasValidLicense(Lcom/avenza/licensing/generated/License;)Z', EXACT_PRO_BODY)
for sig in ['getMapImportLimit()I', 'getMaxGeofenceLayerCount()I', 'getMaxIndividualGeofencesCount()I']:
    replace_method(CPP, sig, NEG1_BODY)
replace_method(CPP, 'license()Lcom/avenza/licensing/generated/License;', PRO_BODY)
replace_method(CPP, 'expiry()J', EXPIRY_BODY)

DEVICE_ID = 'smali/com/avenza/utilities/DeviceId.smali'
DEBUG = 'smali/com/avenza/preferences/DebugSettingsFragment.smali'
GET_DEVICE_ID_BODY = [
    '    .locals 3', '',
    '    sget-object v0, Lcom/avenza/AvenzaMaps;->Companion:Lcom/avenza/AvenzaMaps$Companion;',
    '    invoke-virtual {v0}, Lcom/avenza/AvenzaMaps$Companion;->getAppContext()Landroid/content/Context;',
    '    move-result-object v0',
    '    invoke-static {v0}, Landroidx/preference/g;->a(Landroid/content/Context;)Landroid/content/SharedPreferences;',
    '    move-result-object v0',
    '    const-string v1, "deviceId"',
    '    const/4 v2, 0x0',
    '    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;',
    '    move-result-object v0',
    '    if-eqz v0, :cond_regen',
    '    invoke-virtual {v0}, Ljava/lang/String;->length()I',
    '    move-result v1',
    '    const/16 v2, 0x26',
    '    if-ne v1, v2, :cond_regen',
    '    const/16 v1, 0x10',
    '    invoke-virtual {v0, v1}, Ljava/lang/String;->charAt(I)C',
    '    move-result v1',
    '    const/16 v2, 0x34',
    '    if-ne v1, v2, :cond_regen',
    '    return-object v0', '',
    '    :cond_regen',
    '    const/4 v0, 0x1',
    '    invoke-static {v0}, Lcom/avenza/utilities/DeviceId;->resetDeviceId(Z)Ljava/lang/String;',
    '    move-result-object v0',
    '    return-object v0',
]
RESET_DEVICE_ID_BODY = [
    '    .locals 3', '',
    '    sget-object v0, Lcom/avenza/AvenzaMaps;->Companion:Lcom/avenza/AvenzaMaps$Companion;',
    '    invoke-virtual {v0}, Lcom/avenza/AvenzaMaps$Companion;->getAppContext()Landroid/content/Context;',
    '    move-result-object v0',
    '    invoke-static {v0}, Landroidx/preference/g;->a(Landroid/content/Context;)Landroid/content/SharedPreferences;',
    '    move-result-object v0',
    '    invoke-static {}, Ljava/util/UUID;->randomUUID()Ljava/util/UUID;',
    '    move-result-object v1',
    '    invoke-virtual {v1}, Ljava/util/UUID;->toString()Ljava/lang/String;',
    '    move-result-object v1',
    '    const-string v2, "a-"',
    '    invoke-static {v2, v1}, Lo1/t;->a(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;',
    '    move-result-object v1',
    '    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;',
    '    move-result-object v0',
    '    const-string v2, "deviceId"',
    '    invoke-interface {v0, v2, v1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;',
    '    move-result-object v0',
    '    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V',
    '    return-object v1',
]


GET_DEVICE_NAME_BODY = ['    .locals 1', '', '    const-string v0, "Android"', '', '    return-object v0']


def patch_random_device_id():
    replace_method(DEVICE_ID, 'getDeviceId()Ljava/lang/String;', GET_DEVICE_ID_BODY)
    replace_method(DEVICE_ID, 'resetDeviceId(Z)Ljava/lang/String;', RESET_DEVICE_ID_BODY)
    replace_method(DEVICE_ID, 'getDeviceName()Ljava/lang/String;', GET_DEVICE_NAME_BODY)
    full = os.path.join(ROOT, DEBUG)
    s = open(full).read()
    marker = 'const-string p1, "mapStoreDeviceId"'
    if marker not in s:
        raise SystemExit(f'NOT FOUND: {marker} in {DEBUG}')
    if 'Device identifier (random)' not in s:
        anchor = '    if-eqz p1, :cond_10\n'
        idx = s.index(marker)
        pos = s.index(anchor, idx) + len(anchor)
        inject = ('    const-string v2, "Device identifier (random)"\n'
                  '    invoke-virtual {p1, v2}, Landroidx/preference/Preference;->setTitle(Ljava/lang/CharSequence;)V\n\n')
        s = s[:pos] + inject + s[pos:]
        open(full, 'w').write(s)
    print('patched random device id + DebugSettings title')


patch_random_device_id()

GUARDED_DO_IN_BACKGROUND_BODY = [
    '    .locals 2', '',
    '    :try_start_0',
    '    invoke-virtual {p0, p1}, Lcom/facebook/react/bridge/GuardedAsyncTask;->doInBackgroundGuarded([Ljava/lang/Object;)V',
    '    :try_end_0',
    '    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0',
    '',
    '    goto :goto_0',
    '',
    '    :catch_0',
    '    move-exception v0',
    '',
    '    iget-object v1, p0, Lcom/facebook/react/bridge/GuardedAsyncTask;->exceptionHandler:Lcom/facebook/react/bridge/JSExceptionHandler;',
    '',
    '    invoke-interface {v1, v0}, Lcom/facebook/react/bridge/JSExceptionHandler;->handleException(Ljava/lang/Exception;)V',
    '',
    '    :goto_0',
    '    const/4 v0, 0x0',
    '',
    '    return-object v0',
]


def patch_guarded_async_task():
    replace_method(
        'smali_classes3/com/facebook/react/bridge/GuardedAsyncTask.smali',
        'doInBackground([Ljava/lang/Object;)Ljava/lang/Void;',
        GUARDED_DO_IN_BACKGROUND_BODY,
    )
    print('patched GuardedAsyncTask.doInBackground')


patch_guarded_async_task()

_HERE = os.path.dirname(os.path.abspath(__file__))
_TOOLS = _HERE if os.path.basename(_HERE) == 'tools' else os.path.join(_HERE, 'tools')
sys.path.insert(0, _TOOLS)
from restore_vmrunner_stubs import apply as _restore_vmrunner_stubs
_restore_vmrunner_stubs(ROOT)
