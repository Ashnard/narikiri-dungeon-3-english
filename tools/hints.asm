; Mission hints on the deployment page. tools/hints.py installs this code.
.gba
.thumb
.create "build/hints.bin", 0x0810C400
; Called instead of 080D59DC, which returns the text shown for "Deploy".
; The caller's stack holds the six texts of the deployment menu. Entry 4 is
; the team screen and entry 5 the costume screen.
    push {r4,r5,lr}
    bl 0x080D59DC
    mov r5,r0
    ldr r0,=0x02002604
    mov r4,0
    ldrsb r4,[r0,r4]    ; mission number from 0
    cmp r4,COUNT
    bcs done            ; also skips -1
    ldr r0,=0x6BF
    add r0,r0,r4
    bl 0x0800816C       ; already cleared?
    cmp r0,0
    bne done
    lsl r4,r4,3
    ldr r0,=TABLE
    add r4,r4,r0
    ldr r0,[r4]
    cmp r0,0
    beq costume
    str r0,[sp,12+16]
costume:
    ldr r0,[r4,4]
    cmp r0,0
    beq done
    str r0,[sp,12+20]
done:
    mov r0,r5
    pop {r4,r5}
    pop {r1}
    bx r1
.pool
.close
