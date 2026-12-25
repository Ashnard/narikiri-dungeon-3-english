.gba
.thumb
.create "build/battle.bin", 0x08FD3800
; Replaces 080167B0. Copies a message to the buffer at r0+4 with leading
; spaces that center it in the box. The original counts letters as 12 pixels.
; r0 message window. r1 text. The buffer holds 44 bytes.
center:
    push {r4-r6,lr}
    add r4,r0,4
    mov r5,r1
    mov r2,0            ; width
    mov r3,r1
    ldr r6,=0x08FC0000+WIDTHS
measure:
    ldrb r0,[r3]
    cmp r0,0
    beq measured
    add r3,1
    cmp r0,0x80
    blo latin
    cmp r0,0xA0
    blo double
    cmp r0,0xE0
    blo kana
double:
    add r3,1
kana:
    add r2,12
    b measure
latin:
    sub r0,32
    ldrb r0,[r6,r0]
    add r2,r2,r0
    b measure
measured:
    mov r0,228
    sub r0,r0,r2
    asr r2,r0,1
wide:
    cmp r2,12
    blt narrow
    mov r0,0x81
    strb r0,[r4]
    mov r0,0x40
    strb r0,[r4,1]
    add r4,2
    sub r2,12
    b wide
narrow:
    cmp r2,4
    blt copy
    mov r0,32
    strb r0,[r4]
    add r4,1
    sub r2,4
    b narrow
copy:
    mov r0,r4
    mov r1,r5
    ldr r3,=0x080DDB45
    bl call
    pop {r4-r6}
    pop {r0}
    bx r0
call:
    bx r3
.pool
.close
