.gba
.thumb
.create "build/vwf.bin", 0x08FC0000
; Called instead of the dispatcher's load and newline test. r7 holds
; the horizontal pixel remainder within the engine's current 12px cell.
dispatch:
    ldrb r2,[r4]
    cmp r2,10
    bne ordinary
    mov r7,0
    ldrb r0,[r5,2]
    ldr r3,=0x08001515
    bx r3
ordinary:
    ldr r3,=0x08001525
    bx r3
.pool
.align 4
doublebyte:
    bl draw
    ldr r3,=0x08001561
    bx r3
singlebyte:
    bl draw
    ldr r3,=0x08001603
    bx r3
.pool

; r2 native glyph index. r4 source text. r5 window.
draw:
    push {r4-r6,lr}
    ldrb r0,[r4]
    sub r0,32
    cmp r0,94
    bls latin
    cmp r0,0x62         ; only 81xx and 82xx have a narrow twin
    bhi native
    ; Entered names are stored in full-width characters. Look each one up in
    ; the game's ASCII to full-width table and draw the narrow glyph. Skip the
    ; space, because tools/battle.asm centers messages with 12-pixel spaces.
    ldrb r1,[r4,1]
    lsl r1,r1,8
    add r1,r1,r0
    add r1,32
    ldr r3,=0x080FFE80
    mov r0,1
twin:
    lsl r6,r0,1
    ldrh r6,[r3,r6]
    cmp r6,r1
    beq latin
    add r0,1
    cmp r0,94
    bls twin
    b native
latin:
    ldr r1,=widths
    ldrb r6,[r1,r0]
    lsl r0,r0,5
    ldr r4,=widths+96
    add r4,r4,r0
    b position
native:
    ; Keep the original fast blit when Japanese starts on a cell boundary.
    cmp r7,0
    bne mixed
    ldrb r0,[r5,4]
    ldrb r1,[r5,5]
    bl fixed
    ldrb r0,[r5,4]
    add r0,1
    strb r0,[r5,4]
    pop {r4-r6,pc}
fixed:
    ldr r3,=0x08001415
    bx r3
mixed:
    lsl r2,r2,5
    ldr r4,=0x080DDCC4
    add r4,r4,r2
    mov r6,12
position:
    ldrb r0,[r5,4]
    ldrb r1,[r5,2]
    add r2,r0,1
    cmp r2,r1
    blo fits
    add r2,r7,r6
    cmp r2,12
    bls fits
    strb r1,[r5,4]
    mov r7,0
    bl wrap
    ldrb r0,[r5,4]
fits:
    mov r1,12
    mul r0,r1
    add r0,r0,r7
    ldrb r1,[r5,5]
    mov r2,120
    mul r1,r2
    lsl r1,r1,4
    ldr r2,=0x03000560
    add r1,r1,r2
    push {r5-r7}
    mov r7,0
    ; Each column occupies one nibble of 16 rows in two GBA tiles.
column:
    lsr r2,r0,3
    lsl r2,r2,5
    add r2,r2,r1
    mov r3,7
    and r3,r0
    lsl r3,r3,2
    push {r0-r1,r4,r6,r7}
    mov r0,15
    lsl r0,r3
    mvn r0,r0
    ldr r1,=0x03001464
    mov r5,16
row:
    ldrh r6,[r4]
    add r4,2
    lsr r6,r7
    mov r7,1
    and r6,r7
    ldrb r6,[r1,r6]
    mov r7,15
    and r6,r7
    lsl r6,r3
    ldr r7,[r2]
    and r7,r0
    orr r7,r6
    str r7,[r2]
    add r2,4
    sub r5,1
    cmp r5,8
    bne sameTile
    mov r7,232
    lsl r7,r7,2
    add r2,r2,r7
sameTile:
    ldr r7,[sp,16]
    cmp r5,0
    bne row
    pop {r0-r1,r4,r6,r7}
    add r0,1
    add r7,1
    sub r6,1
    bne column
    pop {r5-r7}
    add r7,r7,r6
    cmp r7,12
    blo done
    sub r7,12
    ldrb r0,[r5,4]
    add r0,1
    strb r0,[r5,4]
done:
    pop {r4-r6,pc}
wrap:
    ldr r3,=0x08001461
    bx r3
.pool

; Replaces 080021A8. The victory and defeat conditions are drawn as one
; 16x16 sprite per two bytes, twelve pixels apart. The original expects a
; double-byte character in each. Draw a twelve-pixel slice of the whole line.
; r0 cleared 128-byte sprite. r1 text at this sprite. r6 sprite index.
.align 4
slice:
    push {r4-r7,lr}
    sub sp,12
    mov r4,r0
    lsl r2,r6,1
    sub r5,r1,r2
    add r2,r2,r6
    lsl r6,r2,2         ; first pixel of the slice
    ldr r0,=0x03001462
    ldrb r0,[r0]
    str r0,[sp]
    mov r0,0
    bl palette
    ldr r0,=0x03001464
    ldrb r0,[r0,1]
    mov r1,15
    and r0,r1
    str r0,[sp,4]       ; ink color
    mov r7,0            ; pen
nextChar:
    ldrb r0,[r5]
    cmp r0,10
    beq sliceDone
    cmp r0,0
    beq sliceDone
    cmp r0,0x80
    bhs wideChar
    add r5,1
    sub r0,32
    ldr r1,=widths
    ldrb r2,[r1,r0]
    lsl r0,r0,5
    add r1,96
    add r1,r1,r0
    b glyph
wideChar:
    ldrb r1,[r5,1]
    add r5,2
    cmp r0,0x87
    bls lowPage
    sub r0,4
lowPage:
    sub r0,0x81
    lsl r2,r0,1
    add r0,r0,r2
    lsl r0,r0,6
    add r0,r0,r1
    sub r0,0x40
    lsl r0,r0,5
    ldr r1,=0x080DDCC4
    add r1,r1,r0
    mov r2,12
glyph:
    str r5,[sp,8]
    mov r3,0
glyphColumn:
    add r0,r7,r3
    sub r0,r0,r6
    cmp r0,12
    bhs outside
    push {r1-r3,r6,r7}
    lsr r5,r0,3
    lsl r5,r5,5
    add r5,r5,r4
    mov r6,7
    and r0,r6
    lsl r0,r0,2
    ldr r7,[sp,24]      ; ink color, below five saved registers
    lsl r7,r0
    mov r6,0
glyphRow:
    ldrh r2,[r1]
    add r1,2
    lsr r2,r3
    lsr r2,r2,1
    bcc blank
    ldr r0,[r5]
    orr r0,r7
    str r0,[r5]
blank:
    add r5,4
    add r6,1
    cmp r6,8
    bne sameHalf
    add r5,32
sameHalf:
    cmp r6,16
    bne glyphRow
    pop {r1-r3,r6,r7}
outside:
    add r3,1
    cmp r3,r2
    bne glyphColumn
    add r7,r7,r2
    ldr r5,[sp,8]
    b nextChar
sliceDone:
    ldr r0,[sp]
    bl palette
    add sp,12
    pop {r4-r7,pc}
palette:
    ldr r3,=0x08002101
    bx r3
.pool
.align 4
widths:
.incbin "build/latin.bin"
.close
