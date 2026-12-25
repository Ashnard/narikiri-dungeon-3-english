"""First mission command buttons. Tiles are stored in OAM object order."""
import struct
import vwf
from opening import unpack, pack

BASE = 0xe72ee0
LABELS = ("End Turn","Change","Minimap","Victory","Enemies","Retreat",
          "Settings","Suspend","Move","Artes","Items","Cook","Status","Lineup","Tactics")
LAYOUTS = [(4,4),(4,4),(1,2,2,2,1),(1,4,2,1),(4,4),
           (1,4,2,1),(1,4,2,1),(1,4,2,1),(4,4),(4,4),(1,4,2,1),
           (4,4),(4,4),(4,4),(1,4,2,1)]


def order(index):
    widths = LAYOUTS[index]
    if index in (1,2,4,5,6,7):
        widths = reversed(widths)
        x = 8
        step = -1
    else:
        x = 0
        step = 1
    for width in widths:
        left = min(x,x+step*width)
        for row in (0,8):
            yield from range(row+left,row+left+width)
        x += step*width


def buttons(src):
    offsets = struct.unpack_from("<16I",src,BASE+4)
    for i,(a,b) in enumerate(zip(offsets,offsets[1:])):
        data = unpack(src[BASE+a:BASE+b],512)
        tiles = [None]*16
        for j,tile in enumerate(order(i)):
            tiles[tile] = data[j*32:j*32+32]
        yield b"".join(tiles)


def pixel(x,y):
    return (y//8*8+x//8)*32+y%8*4+x%8//2, (x%2)*4


def draw(template, label, font):
    data = bytearray(template)
    def put(x,y,color):
        p,shift = pixel(x,y)
        data[p] = (data[p] & ~(15<<shift)) | (color<<shift)
    # Reuse the clean margins and studs from the original Move button.
    for y in range(2,14):
        for x in range(7,57):
            put(x,y,3)
    width = vwf.measure(label,font)-1
    if width>50:
        raise ValueError(label)
    left = (64-width)//2
    for c in label.encode("ascii"):
        index = c-32
        for row,bits in enumerate(struct.unpack_from("<16H",font,96+32*index)):
            for j in range(12):
                if bits & (1<<j):
                    put(left+j,row+1,8)
        left += font[index]
    return data


BANNERS = ((0xe7257c,0xe72a9c,"Mission Start!",96),
           (0xe72a9c,0xe72ca8,"Victory",64),
           (0xe72ca8,0xe72ec0,"Defeat",64))  # shared palette starts at E72EC0


def banner(label,width,font):
    # 64x32 object, preceded in memory by the right 32x32 on Mission Start.
    data = bytearray(width*16)
    ink = set()
    left = (width-vwf.measure(label,font))//2
    for c in label.encode("ascii"):
        index = c-32
        for row,bits in enumerate(struct.unpack_from("<16H",font,96+32*index)):
            for j in range(12):
                if bits & (1<<j):
                    ink.add((left+j,9+row))
        left += font[index]
    if width==96:
        for x in range(6,90):
            ink.update(((x,6),(x,25)))
    colors = {(x+dx,y+dy):5 for x,y in ink for dx in (-1,0,1) for dy in (-1,0,1,2)}
    colors.update({(x,y):1 if y<=15 else 2 for x,y in ink})
    for (x,y),color in colors.items():
        if not (0<=x<width and 0<=y<32):
            raise ValueError(label)
        tile = (y//8*4+(x-64)//8 if x>=64 else
                (width-64)//2+y//8*8+x//8)
        data[tile*32+y%8*4+x%8//2] |= color << (x%2*4)
    return data


RESULTS = ((0xe717e8,0xe71ec8,"VICTORY!"),(0xe71ec8,0xe7257c,"DEFEAT"))


def result_banner(original, label, font):
    # Two 64x32 sprites followed by a narrow 8x32 strip. Preserve the
    # gilded rule and the original English subtitle in rows 21 through 31.
    data = bytearray(original)
    ink = set()
    left = (136-2*vwf.measure(label,font))//2
    for c in label.encode("ascii"):
        i = c-32
        for y,bits in enumerate(struct.unpack_from("<16H",font,96+32*i)):
            for x in range(12):
                if bits & (1<<x):
                    ink.update((left+2*x+dx,2*y+dy) for dx in (0,1) for dy in (0,1))
        left += 2*font[i]
    ys = [y for x,y in ink]
    offset = (20-max(ys)-min(ys))//2
    ink = {(x,y+offset) for x,y in ink}
    if any(not (1<=x<135 and 1<=y<20) for x,y in ink):
        raise ValueError(label)
    pixels = {(x+i,y+j):5 for x,y in ink for i in (-1,0,1) for j in (-1,0,1,2)}
    for x,y in ink:
        pixels[x,y] = (1 if y<10 else 2) if (x,y+1) in ink else 3
    for y in range(21):
        for x in range(0,136,2):
            tile = x//64*32+y//8*(8 if x<128 else 1)+x%64//8
            data[tile*32+y%8*4+x%8//2] = pixels.get((x,y),0) | pixels.get((x+1,y),0)<<4
    return data


# Turn banner, and the countdown used in Druaga's Tower. The words sit
# between the left cap and the colon in columns of 4, 1 (, 4, 1) tiles.
TURNS = ((0xe74a60,0xe74bd8,640,(4,1),"Turn"),
         (0xe74bd8,0xe74e48,960,(4,1,4,1),"Turns left"))


def turn_label(src,font,banner=TURNS[0]):
    a,b,size,columns,label = banner
    data = bytearray(unpack(src[a:b],size))
    tiles = {}
    first,column = 2,0
    for width in columns:
        for i in range(width*2):
            tiles[column+i%width,i//width] = first+i
        first += width*2
        column += width
    def dot(x,y,color):
        pos = tiles[x//8,y//8]*32+y%8*4+x%8//2
        shift = x%2*4
        data[pos] = (data[pos]&~(15<<shift)) | (color<<shift)
    for x in range(column*8):
        for y in range(2,14):
            dot(x,y,3)
    left = (column*8-vwf.measure(label,font))//2
    for c in label.encode("ascii"):
        i = c-32
        for y,row in enumerate(struct.unpack_from("<16H",font,96+i*32)):
            for x in range(12):
                if row & (1<<x):
                    dot(left+x,y+1,8)
        left += font[i]
    return data


def patch(src,font):
    if struct.unpack_from("<I",src,BASE)[0]!=28:
        raise ValueError("Unexpected command archive")
    start,end = 0xe72f54,0xe74858
    template = list(buttons(src))[8]
    pool = bytearray()
    offsets = []
    for i,label in enumerate(LABELS):
        pixels = draw(template,label,font)
        data = b"".join(pixels[t*32:t*32+32] for t in order(i))
        offsets.append(start+len(pool)-BASE)
        pool.extend(pack(data))
        pool.extend(bytes(-len(pool)%4))
    if len(pool)>end-start:
        raise ValueError("Commands exceed original archive")
    out = bytearray(src)
    for turn in TURNS:
        a,b = turn[:2]
        encoded = pack(turn_label(src,font,turn))
        if len(encoded)>b-a:
            raise ValueError("Turn graphic too large")
        out[a:b] = encoded.ljust(b-a,b"\0")
    for a,b,label in RESULTS:
        data = result_banner(unpack(src[a:b],2176),label,font)
        encoded = pack(data)
        if len(encoded)>b-a:
            raise ValueError(label)
        out[a:b] = encoded.ljust(b-a,b"\0")
    # The ten-cell unit panel already shows all three portraits. Label it
    # with its leader's name, avoiding a suffix that wraps long names.
    if src[0xaf878:0xaf87c] != bytes.fromhex("fc741408"):
        raise ValueError("Unexpected unit panel suffix")
    struct.pack_into("<I",out,0xaf878,0x081474ff)  # terminator after チーム
    for a,b,label,width in BANNERS:
        unpack(src[a:b],width*16)
        encoded = pack(banner(label,width,font))
        if len(encoded)>b-a:
            raise ValueError(label)
        out[a:b] = encoded.ljust(b-a,b"\0")
    out[start:end] = pool.ljust(end-start,b"\0")
    struct.pack_into("<15I",out,BASE+4,*offsets)
    for pos in (0x14738c,0x147420):
        jp = "%0g:%hｹｯﾃｲ%h/%1g:ｷｬﾝｾﾙ".encode("cp932")
        if src[pos:pos+len(jp)]!=jp:
            raise ValueError("Unexpected order prompt")
        out[pos:pos+len(jp)] = b"%0g:OK/%1g:Cancel".ljust(len(jp),b"\0")
    return bytes(out)
