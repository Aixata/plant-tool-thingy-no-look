import os


def _find_method(lines, signature):
    for i, line in enumerate(lines):
        if line.startswith('.method') and signature in line:
            return i
    return None


def replace_method(root, path, signature, body):
    full = os.path.join(root, path)
    s = open(full).read()
    lines = s.splitlines(keepends=True)
    start = _find_method(lines, signature)
    if start is None:
        raise SystemExit(f'NOT FOUND: {signature} in {path}')
    end = None
    for j in range(start, len(lines)):
        if lines[j].startswith('.end method'):
            end = j
            break
    if end is None:
        raise SystemExit(f'NO END: {signature} in {path}')
    header = lines[start].rstrip('\n')
    new = [header + '\n'] + [b + '\n' for b in body] + ['.end method\n']
    lines[start:end + 1] = new
    open(full, 'w').write(''.join(lines))
    print('restored', path, signature)


def ensure_method(root, path, signature, header, body):
    full = os.path.join(root, path)
    s = open(full).read()
    lines = s.splitlines(keepends=True)
    start = _find_method(lines, signature)
    if start is not None:
        end = None
        for j in range(start, len(lines)):
            if lines[j].startswith('.end method'):
                end = j
                break
        if end is None:
            raise SystemExit(f'NO END: {signature} in {path}')
        lines[start:end + 1] = [header + '\n'] + [b + '\n' for b in body] + ['.end method\n']
    else:
        marker = '# virtual methods\n'
        idx = None
        for i, line in enumerate(lines):
            if line == marker:
                idx = i
                break
        block = [header + '\n'] + [b + '\n' for b in body] + ['.end method\n', '\n']
        if idx is None:
            lines.extend(['\n'] + block)
        else:
            lines[idx:idx] = block
    open(full, 'w').write(''.join(lines))
    print('ensured', path, signature)


FILE_UTIL_BODY = [
    '    .locals 4', '',
    '    :try_start_0',
    '    const/4 v2, 0x0',
    '    aget-object v0, p1, v2',
    '    check-cast v0, [Ljava/lang/String;',
    '    const/4 v2, 0x0',
    '    aget-object v0, v0, v2',
    '',
    '    invoke-static {v0}, Landroid/net/Uri;->parse(Ljava/lang/String;)Landroid/net/Uri;',
    '    move-result-object v1',
    '',
    '    invoke-virtual {v1}, Landroid/net/Uri;->getScheme()Ljava/lang/String;',
    '    move-result-object v2',
    '    const-string v3, "http"',
    '    invoke-virtual {v2, v3}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z',
    '    move-result v2',
    '    if-eqz v2, :cond_content',
    '',
    '    iget-object v2, p0, Lcom/rnmaps/maps/a;->a:Landroid/content/Context;',
    '    invoke-static {v2, v1}, Lcom/rnmaps/maps/a;->a(Landroid/content/Context;Landroid/net/Uri;)Ljava/io/FileInputStream;',
    '    move-result-object v0',
    '    goto :goto_0',
    '',
    '    :cond_content',
    '    iget-object v2, p0, Lcom/rnmaps/maps/a;->a:Landroid/content/Context;',
    '    invoke-virtual {v2}, Landroid/content/Context;->getContentResolver()Landroid/content/ContentResolver;',
    '    move-result-object v2',
    '    invoke-virtual {v2, v1}, Landroid/content/ContentResolver;->openInputStream(Landroid/net/Uri;)Ljava/io/InputStream;',
    '    move-result-object v0',
    '',
    '    :goto_0',
    '    return-object v0',
    '    :try_end_0',
    '    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0',
    '',
    '    :catch_0',
    '    move-exception v0',
    '    const/4 v0, 0x0',
    '    return-object v0',
]

KML_DO_IN_BACKGROUND_BODY = [
    '    .locals 2', '',
    '    :try_start_0',
    '    iget-object v0, p0, Luk/m$a;->b:Luk/m;',
    '    iget-object v1, p0, Luk/m$a;->a:Ljava/lang/String;',
    '    invoke-static {v0, v1}, Luk/m;->h(Luk/m;Ljava/lang/String;)Landroid/graphics/Bitmap;',
    '    move-result-object v0',
    '    :try_end_0',
    '    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0',
    '    return-object v0',
    '',
    '    :catch_0',
    '    move-exception v1',
    '    invoke-virtual {v1}, Ljava/lang/Throwable;->printStackTrace()V',
    '    const/4 v0, 0x0',
    '    return-object v0',
]

KML_B_DO_IN_BACKGROUND_BODY = [
    line.replace('Luk/m$a;', 'Luk/m$b;') for line in KML_DO_IN_BACKGROUND_BODY
]

DROPBOX_TOKEN_BODY = [
    '    .locals 5', '',
    '    :try_start_0',
    '    iget-object v0, p0, Llc/c;->b:Ljc/m;',
    '    iget-object v1, p0, Llc/c;->c:Ljc/n;',
    '    iget-object v2, p0, Llc/c;->a:Ljava/lang/String;',
    '    iget-object v3, p0, Llc/c;->d:Ljava/lang/String;',
    '    iget-object v4, p0, Llc/c;->e:Ljc/k;',
    '    invoke-static {v0, v1, v2, v3, v4}, Llc/c;->a$001(Ljc/m;Ljc/n;Ljava/lang/String;Ljava/lang/String;Ljc/k;)Ljc/h;',
    '    move-result-object v0',
    '    :try_end_0',
    '    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0',
    '    return-object v0',
    '',
    '    :catch_0',
    '    move-exception v0',
    '    const/4 v0, 0x0',
    '    return-object v0',
]

ALARM_RECEIVER_BODY = [
    '    .locals 8', '',
    '    invoke-virtual {p2}, Landroid/content/Intent;->getData()Landroid/net/Uri;',
    '    move-result-object v0',
    '    const-string v1, "backendName"',
    '    invoke-virtual {v0, v1}, Landroid/net/Uri;->getQueryParameter(Ljava/lang/String;)Ljava/lang/String;',
    '    move-result-object v0',
    '',
    '    invoke-virtual {p2}, Landroid/content/Intent;->getData()Landroid/net/Uri;',
    '    move-result-object v1',
    '    const-string v2, "extras"',
    '    invoke-virtual {v1, v2}, Landroid/net/Uri;->getQueryParameter(Ljava/lang/String;)Ljava/lang/String;',
    '    move-result-object v1',
    '',
    '    invoke-virtual {p2}, Landroid/content/Intent;->getData()Landroid/net/Uri;',
    '    move-result-object v2',
    '    const-string v3, "priority"',
    '    invoke-virtual {v2, v3}, Landroid/net/Uri;->getQueryParameter(Ljava/lang/String;)Ljava/lang/String;',
    '    move-result-object v2',
    '    invoke-static {v2}, Ljava/lang/Integer;->valueOf(Ljava/lang/String;)Ljava/lang/Integer;',
    '    move-result-object v2',
    '    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I',
    '    move-result v2',
    '',
    '    invoke-virtual {p2}, Landroid/content/Intent;->getExtras()Landroid/os/Bundle;',
    '    move-result-object v3',
    '    const-string v4, "attemptNumber"',
    '    invoke-virtual {v3, v4}, Landroid/os/BaseBundle;->getInt(Ljava/lang/String;)I',
    '    move-result v3',
    '',
    '    invoke-static {p1}, Lki/q;->b(Landroid/content/Context;)V',
    '    invoke-static {v2}, Lui/a;->b(I)Lhi/c;',
    '    move-result-object v2',
    '',
    '    if-eqz v1, :cond_no_extras',
    '    const/4 v4, 0x0',
    '    invoke-static {v1, v4}, Landroid/util/Base64;->decode(Ljava/lang/String;I)[B',
    '    move-result-object v1',
    '    goto :goto_extras',
    '',
    '    :cond_no_extras',
    '    const/4 v1, 0x0',
    '',
    '    :goto_extras',
    '    new-instance v4, Lki/d;',
    '    invoke-direct {v4, v0, v1, v2}, Lki/d;-><init>(Ljava/lang/String;[BLhi/c;)V',
    '',
    '    invoke-static {}, Lki/q;->a()Lki/q;',
    '    move-result-object v0',
    '    iget-object v0, v0, Lki/q;->d:Lqi/n;',
    '',
    '    new-instance v1, Lqi/a;',
    '    invoke-direct {v1}, Lqi/a;-><init>()V',
    '    new-instance v2, Lqi/m;',
    '    invoke-direct {v2, v0, v4, v3, v1}, Lqi/m;-><init>(Lqi/n;Lki/d;ILjava/lang/Runnable;)V',
    '',
    '    iget-object v0, v0, Lqi/n;->e:Ljava/util/concurrent/Executor;',
    '    invoke-interface {v0, v2}, Ljava/util/concurrent/Executor;->execute(Ljava/lang/Runnable;)V',
    '    return-void',
]

DIAGNOSTICS_RECEIVER_BODY = [
    '    .locals 5', '',
    '    if-eqz p2, :cond_return', '',
    '    invoke-static {}, Lj7/s;->c()Lj7/s;',
    '    move-result-object v0',
    '    sget-object v1, Landroidx/work/impl/diagnostics/DiagnosticsReceiver;->a:Ljava/lang/String;',
    '    const-string v2, "Requesting diagnostics"',
    '    invoke-virtual {v0, v1, v2}, Lj7/s;->a(Ljava/lang/String;Ljava/lang/String;)V',
    '',
    '    :try_start_0',
    '    new-instance v0, Lj7/v$a;',
    '    const-class v1, Landroidx/work/impl/workers/DiagnosticsWorker;',
    '    invoke-direct {v0, v1}, Lj7/v$a;-><init>(Ljava/lang/Class;)V',
    '    invoke-virtual {v0}, Lj7/v$a;->b()Lj7/v;',
    '    move-result-object v0',
    '',
    '    invoke-static {p1}, Lk7/w0;->g(Landroid/content/Context;)Lk7/w0;',
    '    move-result-object v1',
    '    new-instance v2, Ljava/util/ArrayList;',
    '    invoke-direct {v2}, Ljava/util/ArrayList;-><init>()V',
    '    invoke-virtual {v2, v0}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z',
    '    invoke-virtual {v2}, Ljava/util/ArrayList;->isEmpty()Z',
    '    move-result v3',
    '    if-nez v3, :cond_try_end',
    '    const/4 v3, 0x0',
    '    invoke-virtual {v1, v3, v2}, Lk7/w0;->d(Ljava/lang/String;Ljava/util/List;)Lk7/e0;',
    '    move-result-object v1',
    '    invoke-virtual {v1}, Lk7/e0;->n()Lj7/w;',
    '    :cond_try_end',
    '    :try_end_0',
    '    .catch Ljava/lang/IllegalStateException; {:try_start_0 .. :try_end_0} :catch_0',
    '    goto :goto_0',
    '',
    '    :catch_0',
    '    move-exception v0',
    '    invoke-static {}, Lj7/s;->c()Lj7/s;',
    '    move-result-object v1',
    '    sget-object v2, Landroidx/work/impl/diagnostics/DiagnosticsReceiver;->a:Ljava/lang/String;',
    '    const-string v3, "WorkManager is not initialized"',
    '    invoke-virtual {v1, v2, v3, v0}, Lj7/s;->b(Ljava/lang/String;Ljava/lang/String;Ljava/lang/Throwable;)V',
    '',
    '    :goto_0',
    '    :cond_return',
    '    return-void',
]

P7_RECEIVER_BODY = [
    '    .locals 1', '',
    '    iget-object v0, p0, Lp7/e;->a:Lp7/f;',
    '    invoke-virtual {v0, p2}, Lp7/f;->b(Landroid/content/Intent;)V',
    '    return-void',
]

APCOMPAT_RECEIVER_BODY = [
    '    .locals 1', '',
    '    iget-object v0, p0, Lj/h$k$a;->a:Lj/h$k;',
    '    invoke-virtual {v0}, Lj/h$k;->d()V',
    '    return-void',
]

INACTIVITY_RECEIVER_BODY = [
    '    .locals 4', '',
    '    invoke-virtual {p2}, Landroid/content/Intent;->getAction()Ljava/lang/String;',
    '    move-result-object v0',
    '    const-string v1, "android.intent.action.BATTERY_CHANGED"',
    '    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z',
    '    move-result v0',
    '    if-eqz v0, :cond_done',
    '',
    '    const-string v0, "plugged"',
    '    const/4 v1, -0x1',
    '    invoke-virtual {p2, v0, v1}, Landroid/content/Intent;->getIntExtra(Ljava/lang/String;I)I',
    '    move-result v0',
    '    const/4 v1, 0x0',
    '    if-gtz v0, :cond_on_battery',
    '    goto :goto_post',
    '    :cond_on_battery',
    '    const/4 v1, 0x1',
    '    :goto_post',
    '    new-instance v2, Ldl/h;',
    '    invoke-direct {v2, p0, v1}, Ldl/h;-><init>(Ldl/i$a;Z)V',
    '    iget-object v3, p0, Ldl/i$a;->a:Ldl/i;',
    '    iget-object v3, v3, Ldl/i;->d:Landroid/os/Handler;',
    '    invoke-virtual {v3, v2}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z',
    '    :cond_done',
    '    return-void',
]

V_A_CONSTRUCTOR = [
    '    .locals 0', '',
    '    invoke-direct {p0, p1}, Lj7/e0$a;-><init>(Ljava/lang/Class;)V',
    '',
    '    return-void',
]

QI_A_CONSTRUCTOR = [
    '    .locals 0', '',
    '    invoke-direct {p0}, Ljava/lang/Object;-><init>()V',
    '',
    '    return-void',
]


def apply(root):
    replace_method(root,
                   'smali_classes3/com/rnmaps/maps/a.smali',
                   'doInBackground([Ljava/lang/Object;)Ljava/lang/Object;',
                   FILE_UTIL_BODY)
    replace_method(root,
                   'smali_classes3/uk/m$a.smali',
                   'doInBackground([Ljava/lang/Object;)Ljava/lang/Object;',
                   KML_DO_IN_BACKGROUND_BODY)
    replace_method(root,
                   'smali_classes3/uk/m$b.smali',
                   'doInBackground([Ljava/lang/Object;)Ljava/lang/Object;',
                   KML_B_DO_IN_BACKGROUND_BODY)
    replace_method(root,
                   'smali_classes3/lc/c.smali',
                   'doInBackground([Ljava/lang/Object;)Ljava/lang/Object;',
                   DROPBOX_TOKEN_BODY)
    replace_method(root,
                   'smali_classes3/com/google/android/datatransport/runtime/scheduling/jobscheduling/AlarmManagerSchedulerBroadcastReceiver.smali',
                   'onReceive(Landroid/content/Context;Landroid/content/Intent;)V',
                   ALARM_RECEIVER_BODY)
    replace_method(root,
                   'smali_classes2/androidx/work/impl/diagnostics/DiagnosticsReceiver.smali',
                   'onReceive(Landroid/content/Context;Landroid/content/Intent;)V',
                   DIAGNOSTICS_RECEIVER_BODY)
    replace_method(root,
                   'smali_classes2/p7/e.smali',
                   'onReceive(Landroid/content/Context;Landroid/content/Intent;)V',
                   P7_RECEIVER_BODY)
    replace_method(root,
                   'smali_classes2/j/h$k$a.smali',
                   'onReceive(Landroid/content/Context;Landroid/content/Intent;)V',
                   APCOMPAT_RECEIVER_BODY)
    replace_method(root,
                   'smali_classes3/dl/i$a.smali',
                   'onReceive(Landroid/content/Context;Landroid/content/Intent;)V',
                   INACTIVITY_RECEIVER_BODY)
    ensure_method(root, 'smali/j7/v$a.smali',
                  'constructor <init>(Ljava/lang/Class;)V',
                  '.method public constructor <init>(Ljava/lang/Class;)V',
                  V_A_CONSTRUCTOR)
    ensure_method(root, 'smali_classes3/qi/a.smali',
                  'constructor <init>()V',
                  '.method public constructor <init>()V',
                  QI_A_CONSTRUCTOR)
