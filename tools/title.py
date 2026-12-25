"""Title menu choices. RLE sprites of 64x32, the last with a 32x32 extension."""
import struct
from opening import pack, unpack

BASE = 0x7b5888
WHITE, SHADE, EDGE = 5, 4, 1
TOP = 9  # aligns the capitals with the cursor and the original kana
# Archive entry, sprite widths, left inset, label. Resume loads a suspend save.
LABELS = ((4,(64,),1,"New Game"), (5,(64,),1,"Continue"),
          (6,(64,32),6,"Resume"))


def render(label, widths, left, font):
    """Double each stroke to match the weight of the original lettering."""
    ink, shade = set(), set()
    for c in label.encode("ascii"):
        i = c-32
        for y,row in enumerate(struct.unpack_from("<16H",font,96+32*i)):
            for x in range(12):
                if row & (1<<x):
                    ink.add((left+x,TOP+y))
                    shade.add((left+x+1,TOP+y))
        left += font[i]+1 if c!=32 else 2
    pixels = {(x+i,y+j):EDGE for x,y in ink|shade
              for i in (-1,0,1) for j in (-1,0,1)}
    pixels.update(dict.fromkeys(shade,SHADE))
    pixels.update(dict.fromkeys(ink,WHITE))
    data = bytearray(sum(widths)*16)
    for (x,y),color in pixels.items():
        if not (0<=x<sum(widths) and 0<=y<32):
            raise ValueError(f"Title label outside its sprite: {label}")
        start, column, width = 0, x, widths[0]
        if x >= width:
            start, column, width = width*16, x-width, widths[1]
        tile = y//8*(width//8)+column//8
        data[start+tile*32+y%8*4+column%8//2] |= color << (column%2*4)
    return bytes(data)


def patch(src, font):
    count,*offsets = struct.unpack_from("<10I",src,BASE)
    if count != 9:
        raise ValueError("Unexpected title archive")
    out = bytearray(src)
    for entry,widths,left,label in LABELS:
        start,end = BASE+offsets[entry],BASE+offsets[entry+1]
        data = render(label,widths,left,font)
        unpack(src[start:end],len(data))
        block = pack(data)
        if len(block)>end-start or unpack(block,len(data))!=data:
            raise ValueError(f"{label}: {len(block)}/{end-start} bytes")
        out[start:end] = block.ljust(end-start,b"\0")
    return bytes(out)
