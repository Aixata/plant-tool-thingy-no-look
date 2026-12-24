.section .text,"ax",@progbits
.global _start
_start:
    bti c
    stp x29, x30, [sp, #-64]!
    stp x19, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    mov x29, sp
    adrp x19, _start
    sub x0, x19, #0x12c000
    movz x1, #0x2, lsl #16
    movk x1, #0x9000
    mov x2, #3
    mov x8, #226
    svc #0
    ldr x25, [x19, #128]
    add x25, x19, x25
    add x22, x19, #256
    mov w23, #200
.Lloop:
    ldr x24, [x22]
    add x24, x19, x24
    ldr w1, [x22, #8]
    add x1, x19, x1
    mov x0, xzr
    blr x25
    str x0, [x24]
    add x22, x22, #16
    subs w23, w23, #1
    b.ne .Lloop
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x19, x22, [sp, #16]
    ldp x29, x30, [sp], #64
    ret
    .org 128
    .quad 18446744073707167696
    .org 256
    .quad 18446744073708326352
    .word 3456
    .word 0
    .quad 18446744073708326360
    .word 3463
    .word 0
    .quad 18446744073708339000
    .word 3471
    .word 0
    .quad 18446744073708340136
    .word 3477
    .word 0
    .quad 18446744073708340296
    .word 3492
    .word 0
    .quad 18446744073708340312
    .word 3512
    .word 0
    .quad 18446744073708342424
    .word 3535
    .word 0
    .quad 18446744073708343176
    .word 3542
    .word 0
    .quad 18446744073708344840
    .word 3551
    .word 0
    .quad 18446744073708346240
    .word 3558
    .word 0
    .quad 18446744073708346256
    .word 3563
    .word 0
    .quad 18446744073708346264
    .word 3570
    .word 0
    .quad 18446744073708346392
    .word 3576
    .word 0
    .quad 18446744073708346408
    .word 3586
    .word 0
    .quad 18446744073708347240
    .word 3593
    .word 0
    .quad 18446744073708347360
    .word 3601
    .word 0
    .quad 18446744073708349408
    .word 3608
    .word 0
    .quad 18446744073708350024
    .word 3618
    .word 0
    .quad 18446744073708350168
    .word 3625
    .word 0
    .quad 18446744073708351528
    .word 3632
    .word 0
    .quad 18446744073708352472
    .word 3637
    .word 0
    .quad 18446744073708354888
    .word 3642
    .word 0
    .quad 18446744073708355560
    .word 3647
    .word 0
    .quad 18446744073708360744
    .word 3655
    .word 0
    .quad 18446744073708362080
    .word 3662
    .word 0
    .quad 18446744073708362240
    .word 3670
    .word 0
    .quad 18446744073708367728
    .word 3680
    .word 0
    .quad 18446744073708368272
    .word 3692
    .word 0
    .quad 18446744073708368280
    .word 3702
    .word 0
    .quad 18446744073708378848
    .word 3709
    .word 0
    .quad 18446744073708380176
    .word 3718
    .word 0
    .quad 18446744073708380184
    .word 3724
    .word 0
    .quad 18446744073708380288
    .word 3729
    .word 0
    .quad 18446744073708380304
    .word 3735
    .word 0
    .quad 18446744073708380312
    .word 3743
    .word 0
    .quad 18446744073708380504
    .word 3750
    .word 0
    .quad 18446744073708380632
    .word 3770
    .word 0
    .quad 18446744073708383376
    .word 3782
    .word 0
    .quad 18446744073708383400
    .word 3790
    .word 0
    .quad 18446744073708384816
    .word 3797
    .word 0
    .quad 18446744073708384824
    .word 3805
    .word 0
    .quad 18446744073708384872
    .word 3813
    .word 0
    .quad 18446744073708388576
    .word 3822
    .word 0
    .quad 18446744073708388584
    .word 3831
    .word 0
    .quad 18446744073708388840
    .word 3840
    .word 0
    .quad 18446744073708388896
    .word 3846
    .word 0
    .quad 18446744073708388904
    .word 3859
    .word 0
    .quad 18446744073708388912
    .word 3865
    .word 0
    .quad 18446744073708388944
    .word 3873
    .word 0
    .quad 18446744073708389288
    .word 3879
    .word 0
    .quad 18446744073708392136
    .word 3886
    .word 0
    .quad 18446744073708392144
    .word 3892
    .word 0
    .quad 18446744073708392272
    .word 3898
    .word 0
    .quad 18446744073708395296
    .word 3904
    .word 0
    .quad 18446744073708395304
    .word 3923
    .word 0
    .quad 18446744073708395312
    .word 3944
    .word 0
    .quad 18446744073708395320
    .word 3966
    .word 0
    .quad 18446744073708395328
    .word 3985
    .word 0
    .quad 18446744073708395336
    .word 3992
    .word 0
    .quad 18446744073708395344
    .word 4007
    .word 0
    .quad 18446744073708395352
    .word 4020
    .word 0
    .quad 18446744073708395360
    .word 4032
    .word 0
    .quad 18446744073708395376
    .word 4045
    .word 0
    .quad 18446744073708395384
    .word 4057
    .word 0
    .quad 18446744073708395400
    .word 4069
    .word 0
    .quad 18446744073708395424
    .word 4080
    .word 0
    .quad 18446744073708395456
    .word 4089
    .word 0
    .quad 18446744073708395472
    .word 4098
    .word 0
    .quad 18446744073708395488
    .word 4113
    .word 0
    .quad 18446744073708395496
    .word 4120
    .word 0
    .quad 18446744073708395528
    .word 4127
    .word 0
    .quad 18446744073708395560
    .word 4133
    .word 0
    .quad 18446744073708395568
    .word 4139
    .word 0
    .quad 18446744073708395592
    .word 4148
    .word 0
    .quad 18446744073708395608
    .word 4159
    .word 0
    .quad 18446744073708395720
    .word 4166
    .word 0
    .quad 18446744073708395728
    .word 4177
    .word 0
    .quad 18446744073708395736
    .word 4191
    .word 0
    .quad 18446744073708395744
    .word 4199
    .word 0
    .quad 18446744073708395776
    .word 4206
    .word 0
    .quad 18446744073708395784
    .word 4218
    .word 0
    .quad 18446744073708397104
    .word 4226
    .word 0
    .quad 18446744073708397368
    .word 4234
    .word 0
    .quad 18446744073708397832
    .word 4249
    .word 0
    .quad 18446744073708399096
    .word 4261
    .word 0
    .quad 18446744073708399104
    .word 4268
    .word 0
    .quad 18446744073708406032
    .word 4273
    .word 0
    .quad 18446744073708406096
    .word 4279
    .word 0
    .quad 18446744073708406104
    .word 4284
    .word 0
    .quad 18446744073708406112
    .word 4293
    .word 0
    .quad 18446744073708406272
    .word 4299
    .word 0
    .quad 18446744073708406280
    .word 4307
    .word 0
    .quad 18446744073708406288
    .word 4317
    .word 0
    .quad 18446744073708406304
    .word 4327
    .word 0
    .quad 18446744073708407264
    .word 4338
    .word 0
    .quad 18446744073708407272
    .word 4361
    .word 0
    .quad 18446744073708407280
    .word 4387
    .word 0
    .quad 18446744073708407288
    .word 4405
    .word 0
    .quad 18446744073708407304
    .word 4423
    .word 0
    .quad 18446744073708407312
    .word 4446
    .word 0
    .quad 18446744073708407320
    .word 4466
    .word 0
    .quad 18446744073708407328
    .word 4489
    .word 0
    .quad 18446744073708407344
    .word 4510
    .word 0
    .quad 18446744073708407352
    .word 4528
    .word 0
    .quad 18446744073708407376
    .word 4556
    .word 0
    .quad 18446744073708407592
    .word 4575
    .word 0
    .quad 18446744073708407624
    .word 4580
    .word 0
    .quad 18446744073708407720
    .word 4588
    .word 0
    .quad 18446744073708407776
    .word 4597
    .word 0
    .quad 18446744073708407928
    .word 4604
    .word 0
    .quad 18446744073708409008
    .word 4613
    .word 0
    .quad 18446744073708409016
    .word 4621
    .word 0
    .quad 18446744073708409024
    .word 4629
    .word 0
    .quad 18446744073708409032
    .word 4638
    .word 0
    .quad 18446744073708409056
    .word 4646
    .word 0
    .quad 18446744073708409072
    .word 4653
    .word 0
    .quad 18446744073708409080
    .word 4660
    .word 0
    .quad 18446744073708409104
    .word 4675
    .word 0
    .quad 18446744073708420376
    .word 4685
    .word 0
    .quad 18446744073708420408
    .word 4695
    .word 0
    .quad 18446744073708420416
    .word 4703
    .word 0
    .quad 18446744073708431016
    .word 4708
    .word 0
    .quad 18446744073708438968
    .word 4716
    .word 0
    .quad 18446744073708438976
    .word 4722
    .word 0
    .quad 18446744073708438992
    .word 4734
    .word 0
    .quad 18446744073708439000
    .word 4740
    .word 0
    .quad 18446744073708439016
    .word 4746
    .word 0
    .quad 18446744073708439024
    .word 4752
    .word 0
    .quad 18446744073708442776
    .word 4758
    .word 0
    .quad 18446744073708444832
    .word 4766
    .word 0
    .quad 18446744073708444992
    .word 4777
    .word 0
    .quad 18446744073708454264
    .word 4784
    .word 0
    .quad 18446744073708467424
    .word 4792
    .word 0
    .quad 18446744073708467456
    .word 4801
    .word 0
    .quad 18446744073708467464
    .word 4807
    .word 0
    .quad 18446744073708467472
    .word 4815
    .word 0
    .quad 18446744073708467480
    .word 4821
    .word 0
    .quad 18446744073708467488
    .word 4828
    .word 0
    .quad 18446744073708468072
    .word 4837
    .word 0
    .quad 18446744073708470160
    .word 4843
    .word 0
    .quad 18446744073708470168
    .word 4855
    .word 0
    .quad 18446744073708470408
    .word 4868
    .word 0
    .quad 18446744073708478192
    .word 4877
    .word 0
    .quad 18446744073708478896
    .word 4886
    .word 0
    .quad 18446744073708478904
    .word 4908
    .word 0
    .quad 18446744073708478912
    .word 4930
    .word 0
    .quad 18446744073708479024
    .word 4952
    .word 0
    .quad 18446744073708479032
    .word 4962
    .word 0
    .quad 18446744073708480696
    .word 4972
    .word 0
    .quad 18446744073708484024
    .word 4998
    .word 0
    .quad 18446744073708486072
    .word 5020
    .word 0
    .quad 18446744073708486080
    .word 5028
    .word 0
    .quad 18446744073708486088
    .word 5036
    .word 0
    .quad 18446744073708486096
    .word 5044
    .word 0
    .quad 18446744073708486104
    .word 5053
    .word 0
    .quad 18446744073708486112
    .word 5060
    .word 0
    .quad 18446744073708486120
    .word 5067
    .word 0
    .quad 18446744073708486128
    .word 5075
    .word 0
    .quad 18446744073708486136
    .word 5084
    .word 0
    .quad 18446744073708486152
    .word 5093
    .word 0
    .quad 18446744073708486208
    .word 5100
    .word 0
    .quad 18446744073708486216
    .word 5110
    .word 0
    .quad 18446744073708486224
    .word 5136
    .word 0
    .quad 18446744073708486232
    .word 5144
    .word 0
    .quad 18446744073708486240
    .word 5151
    .word 0
    .quad 18446744073708486552
    .word 5160
    .word 0
    .quad 18446744073708486560
    .word 5165
    .word 0
    .quad 18446744073708486568
    .word 5173
    .word 0
    .quad 18446744073708486576
    .word 5179
    .word 0
    .quad 18446744073708486632
    .word 5186
    .word 0
    .quad 18446744073708486744
    .word 5194
    .word 0
    .quad 18446744073708486760
    .word 5205
    .word 0
    .quad 18446744073708487080
    .word 5215
    .word 0
    .quad 18446744073708487088
    .word 5225
    .word 0
    .quad 18446744073708487104
    .word 5235
    .word 0
    .quad 18446744073708487208
    .word 5245
    .word 0
    .quad 18446744073708487224
    .word 5256
    .word 0
    .quad 18446744073708487240
    .word 5267
    .word 0
    .quad 18446744073708487248
    .word 5278
    .word 0
    .quad 18446744073708487256
    .word 5289
    .word 0
    .quad 18446744073708487264
    .word 5300
    .word 0
    .quad 18446744073708487280
    .word 5312
    .word 0
    .quad 18446744073708487288
    .word 5323
    .word 0
    .quad 18446744073708487296
    .word 5334
    .word 0
    .quad 18446744073708487328
    .word 5340
    .word 0
    .quad 18446744073708487336
    .word 5351
    .word 0
    .quad 18446744073708487344
    .word 5359
    .word 0
    .quad 18446744073708487352
    .word 5370
    .word 0
    .quad 18446744073708487360
    .word 5378
    .word 0
    .quad 18446744073708487600
    .word 5385
    .word 0
    .quad 18446744073708487616
    .word 5395
    .word 0
    .quad 18446744073708487664
    .word 5405
    .word 0
    .quad 18446744073708487712
    .word 5414
    .word 0
    .quad 18446744073708487720
    .word 5419
    .word 0
    .quad 18446744073708487728
    .word 5428
    .word 0
    .quad 18446744073708487736
    .word 5437
    .word 0
    .quad 18446744073708487744
    .word 5443
    .word 0
    .quad 18446744073708487752
    .word 5453
    .word 0
    .quad 18446744073708487776
    .word 5462
    .word 0
    .quad 18446744073708487784
    .word 5471
    .word 0
    .org 3456
.Lname_2440dd0: .asciz "memcpy"
.Lname_2440dd8: .asciz "memmove"
.Lname_2443f38: .asciz "ldexp"
.Lname_24443a8: .asciz "pthread_create"
.Lname_2444448: .asciz "pthread_setspecific"
.Lname_2444458: .asciz "pthread_cond_clockwait"
.Lname_2444c98: .asciz "sscanf"
.Lname_2444f88: .asciz "strerror"
.Lname_2445608: .asciz "setenv"
.Lname_2445b80: .asciz "pipe"
.Lname_2445b90: .asciz "fdopen"
.Lname_2445b98: .asciz "fgets"
.Lname_2445c18: .asciz "localtime"
.Lname_2445c28: .asciz "timegm"
.Lname_2445f68: .asciz "strtoll"
.Lname_2445fe0: .asciz "strtol"
.Lname_24467e0: .asciz "vsnprintf"
.Lname_2446a48: .asciz "remove"
.Lname_2446ad8: .asciz "gmtime"
.Lname_2447028: .asciz "time"
.Lname_24473d8: .asciz "atof"
.Lname_2447d48: .asciz "atoi"
.Lname_2447fe8: .asciz "wmemchr"
.Lname_2449428: .asciz "mktime"
.Lname_2449960: .asciz "syscall"
.Lname_2449a00: .asciz "getrandom"
.Lname_244af70: .asciz "sched_yield"
.Lname_244b190: .asciz "strtoimax"
.Lname_244b198: .asciz "strtod"
.Lname_244dae0: .asciz "gmtime_r"
.Lname_244e010: .asciz "lseek"
.Lname_244e018: .asciz "feof"
.Lname_244e080: .asciz "ftell"
.Lname_244e090: .asciz "strncpy"
.Lname_244e098: .asciz "strstr"
.Lname_244e158: .asciz "pthread_getspecific"
.Lname_244e1d8: .asciz "setpriority"
.Lname_244ec90: .asciz "wmemcmp"
.Lname_244eca8: .asciz "wcslen"
.Lname_244f230: .asciz "fprintf"
.Lname_244f238: .asciz "bsearch"
.Lname_244f268: .asciz "memalign"
.Lname_24500e0: .asciz "wcstombs"
.Lname_24500e8: .asciz "mbstowcs"
.Lname_24501e8: .asciz "sleep"
.Lname_2450220: .asciz "gettimeofday"
.Lname_2450228: .asciz "times"
.Lname_2450230: .asciz "sysconf"
.Lname_2450250: .asciz "clock"
.Lname_24503a8: .asciz "ferror"
.Lname_2450ec8: .asciz "fputs"
.Lname_2450ed0: .asciz "fputc"
.Lname_2450f50: .asciz "abort"
.Lname_2451b20: .asciz "pthread_mutex_lock"
.Lname_2451b28: .asciz "pthread_mutex_unlock"
.Lname_2451b30: .asciz "pthread_mutex_destroy"
.Lname_2451b38: .asciz "pthread_mutex_init"
.Lname_2451b40: .asciz "sendto"
.Lname_2451b48: .asciz "pthread_detach"
.Lname_2451b50: .asciz "pthread_join"
.Lname_2451b58: .asciz "getaddrinfo"
.Lname_2451b60: .asciz "freeaddrinfo"
.Lname_2451b70: .asciz "getpeername"
.Lname_2451b78: .asciz "getsockname"
.Lname_2451b88: .asciz "setsockopt"
.Lname_2451ba0: .asciz "recvfrom"
.Lname_2451bc0: .asciz "strtok_r"
.Lname_2451bd0: .asciz "if_nametoindex"
.Lname_2451be0: .asciz "listen"
.Lname_2451be8: .asciz "accept"
.Lname_2451c08: .asciz "lseek"
.Lname_2451c28: .asciz "ioctl"
.Lname_2451c30: .asciz "basename"
.Lname_2451c48: .asciz "getpwuid_r"
.Lname_2451c58: .asciz "fflush"
.Lname_2451cc8: .asciz "strerror_r"
.Lname_2451cd0: .asciz "clock_gettime"
.Lname_2451cd8: .asciz "strcspn"
.Lname_2451ce0: .asciz "strspn"
.Lname_2451d00: .asciz "gethostname"
.Lname_2451d08: .asciz "strpbrk"
.Lname_2452230: .asciz "setvbuf"
.Lname_2452338: .asciz "arc4random_buf"
.Lname_2452508: .asciz "strncasecmp"
.Lname_24529f8: .asciz "printf"
.Lname_2452a00: .asciz "puts"
.Lname_2454510: .asciz "fgetc"
.Lname_2454550: .asciz "atol"
.Lname_2454558: .asciz "strtoull"
.Lname_2454560: .asciz "atoll"
.Lname_2454600: .asciz "symlink"
.Lname_2454608: .asciz "setlocale"
.Lname_2454610: .asciz "newlocale"
.Lname_2454620: .asciz "freelocale"
.Lname_24549e0: .asciz "pthread_mutexattr_init"
.Lname_24549e8: .asciz "pthread_mutexattr_settype"
.Lname_24549f0: .asciz "pthread_cond_init"
.Lname_24549f8: .asciz "pthread_cond_wait"
.Lname_2454a08: .asciz "pthread_cond_timedwait"
.Lname_2454a10: .asciz "pthread_cond_signal"
.Lname_2454a18: .asciz "pthread_cond_broadcast"
.Lname_2454a20: .asciz "pthread_cond_destroy"
.Lname_2454a30: .asciz "pthread_attr_init"
.Lname_2454a38: .asciz "pthread_attr_setdetachstate"
.Lname_2454a50: .asciz "pthread_key_delete"
.Lname_2454b28: .asciz "fork"
.Lname_2454b48: .asciz "waitpid"
.Lname_2454ba8: .asciz "vfprintf"
.Lname_2454be0: .asciz "strtof"
.Lname_2454c78: .asciz "mprotect"
.Lname_24550b0: .asciz "opendir"
.Lname_24550b8: .asciz "readdir"
.Lname_24550c0: .asciz "closedir"
.Lname_24550c8: .asciz "statvfs"
.Lname_24550e0: .asciz "rewind"
.Lname_24550f0: .asciz "ungetc"
.Lname_24550f8: .asciz "posix_memalign"
.Lname_2455110: .asciz "getrlimit"
.Lname_2457d18: .asciz "duplocale"
.Lname_2457d38: .asciz "vprintf"
.Lname_2457d40: .asciz "exit"
.Lname_245a6a8: .asciz "putchar"
.Lname_245c5b8: .asciz "iconv"
.Lname_245c5c0: .asciz "iconv_close"
.Lname_245c5d0: .asciz "utime"
.Lname_245c5d8: .asciz "chmod"
.Lname_245c5e8: .asciz "fseek"
.Lname_245c5f0: .asciz "ftell"
.Lname_245d498: .asciz "sprintf"
.Lname_245dca0: .asciz "localeconv"
.Lname_245dd40: .asciz "usleep"
.Lname_2460178: .asciz "memccpy"
.Lname_24634e0: .asciz "iswdigit"
.Lname_2463500: .asciz "prctl"
.Lname_2463508: .asciz "madvise"
.Lname_2463510: .asciz "fsync"
.Lname_2463518: .asciz "wcscmp"
.Lname_2463520: .asciz "wmemmove"
.Lname_2463768: .asciz "tzset"
.Lname_2463f90: .asciz "getnameinfo"
.Lname_2463f98: .asciz "gai_strerror"
.Lname_2464088: .asciz "shutdown"
.Lname_2465ef0: .asciz "clearerr"
.Lname_24661b0: .asciz "pthread_rwlock_rdlock"
.Lname_24661b8: .asciz "pthread_rwlock_wrlock"
.Lname_24661c0: .asciz "pthread_rwlock_unlock"
.Lname_2466230: .asciz "tcgetattr"
.Lname_2466238: .asciz "tcsetattr"
.Lname_24668b8: .asciz "pthread_mutexattr_destroy"
.Lname_24675b8: .asciz "pthread_getschedparam"
.Lname_2467db8: .asciz "strtold"
.Lname_2467dc0: .asciz "wcstoul"
.Lname_2467dc8: .asciz "wcstoll"
.Lname_2467dd0: .asciz "wcstoull"
.Lname_2467dd8: .asciz "wcstof"
.Lname_2467de0: .asciz "wcstod"
.Lname_2467de8: .asciz "wcstold"
.Lname_2467df0: .asciz "snprintf"
.Lname_2467df8: .asciz "swprintf"
.Lname_2467e08: .asciz "wcstol"
.Lname_2467e40: .asciz "vasprintf"
.Lname_2467e48: .asciz "android_set_abort_message"
.Lname_2467e50: .asciz "openlog"
.Lname_2467e58: .asciz "syslog"
.Lname_2467e60: .asciz "closelog"
.Lname_2467f98: .asciz "getc"
.Lname_2467fa0: .asciz "ungetwc"
.Lname_2467fa8: .asciz "getwc"
.Lname_2467fb0: .asciz "fputwc"
.Lname_2467fe8: .asciz "vsscanf"
.Lname_2468058: .asciz "strftime_l"
.Lname_2468068: .asciz "mbsrtowcs"
.Lname_24681a8: .asciz "strcoll_l"
.Lname_24681b0: .asciz "strxfrm_l"
.Lname_24681c0: .asciz "wcscoll_l"
.Lname_2468228: .asciz "iswspace_l"
.Lname_2468238: .asciz "iswcntrl_l"
.Lname_2468248: .asciz "iswalpha_l"
.Lname_2468250: .asciz "iswdigit_l"
.Lname_2468258: .asciz "iswpunct_l"
.Lname_2468260: .asciz "iswxdigit_l"
.Lname_2468270: .asciz "towupper_l"
.Lname_2468278: .asciz "towlower_l"
.Lname_2468280: .asciz "btowc"
.Lname_24682a0: .asciz "wcsnrtombs"
.Lname_24682a8: .asciz "wcrtomb"
.Lname_24682b0: .asciz "mbsnrtowcs"
.Lname_24682b8: .asciz "mbrtowc"
.Lname_24682c0: .asciz "mbtowc"
.Lname_24683b0: .asciz "strtoll_l"
.Lname_24683c0: .asciz "strtold_l"
.Lname_24683f0: .asciz "realpath"
.Lname_2468420: .asciz "link"
.Lname_2468428: .asciz "sendfile"
.Lname_2468430: .asciz "pathconf"
.Lname_2468438: .asciz "chdir"
.Lname_2468440: .asciz "utimensat"
.Lname_2468448: .asciz "fchmodat"
.Lname_2468460: .asciz "unlinkat"
.Lname_2468468: .asciz "truncate"
