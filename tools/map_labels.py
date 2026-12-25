"""Town location tags. Two 32x16 4bpp sprites per location, in separate banks."""
import json
import struct
from check_rom import ROOT
from opening import pack, unpack

BASE = 0x75f474
INDEX = BASE + 4 + 58*4
START, END = 0x7ac6bc, 0x7add88
KEYS = ("古代史研究所 あすなろ園 保安官事務所 なりきりショップ マホの雑貨屋 さくら食堂 "
        "来夢来人ホテル ミナクル広場 森の集会所 町立図書館 レミ遺跡入り口 "
        "ミナミの大橋 日の出橋 夕焼け橋 うさぎ小路").split()

# Hand-lettered rows, MSB left. Narrow letters keep their natural width.
FONT = {
    "A":"699f999", "B":"e99e99e", "C":"7888887", "D":"e99999e",
    "E":"f88e88f", "F":"f88e888", "G":"788b997", "H":"999f999",
    "I":"7222227", "J":"3111196", "K":"99aca99", "L":"888888f",
    "M":"9ff9999", "N":"9ddbb99", "O":"6999996", "P":"e99e888",
    "Q":"69999b61", "R":"e99ea99", "S":"788611e", "T":"7222222",
    "U":"9999996", "V":"9999966", "W":"9999ff9", "X":"9996999",
    "Y":"5552222", "Z":"f11248f",
    "a":"00061797", "b":"088e999e", "c":"00034443", "d":"01179997",
    "e":"00069f87", "f":"034e4444", "g":"0007999716", "h":"088e9999",
    "i":"01011111", "j":"0101111132", "k":"04456465", "l":"01111111",
    "m":"000eff99", "n":"000e9999", "o":"00069996", "p":"000e999e88",
    "q":"0007999711", "r":"00034444", "s":"00034616", "t":"00272221",
    "u":"00099997", "v":"00055552", "w":"00099ff9", "x":"00055255",
    "y":"0009999716", "z":"00071247", "'":"1100000", " ":"0000000"
}


def render(label):
    ink = set()
    x = 1
    for char in label:
        rows = [int(n,16) for n in FONT[char]]
        width = max(rows).bit_length() or 2
        for y,row in enumerate(rows, 3 if len(rows)==7 else 2):
            for dx in range(width):
                if row & (1 << (width-1-dx)):
                    ink.add((x+dx,y))
        x += width+1
    if not ink or x>64:
        raise ValueError(f"Map label needs {x} pixels: {label}")
    pixels = {(i+dx,j+dy):1 for i,j in ink for dx in (-1,0,1) for dy in (-1,0,1)}
    pixels.update(dict.fromkeys(ink,2))
    for i in range(x):
        for y in (12,13,14):
            pixels[i,y] = 2 if y==13 and 0<i<x-1 else 1
    buf = bytearray(512)
    for (i,j),color in pixels.items():
        tile = i//32*8 + j//8*4 + i%32//8
        buf[tile*32+j%8*4+i%8//2] |= color << (i%2*4)
    return buf[:256], buf[256:]


def patch(src):
    labels = json.loads((ROOT/"map_labels.json").read_text("utf8"))
    old = [BASE+p for p in struct.unpack_from("<31I",src,INDEX)]
    if old[0]!=START or old[-1]!=END or set(labels)!=set(KEYS):
        raise ValueError("Unexpected map archive or location list")
    halves = [render(labels[key]) for key in KEYS]
    pool = bytearray()
    offsets = []
    for i,(a,b) in enumerate(zip(old,old[1:])):
        unpack(src[a:b],256)
        data = halves[i%15][i//15]
        block = pack(data)
        if unpack(block,256)!=data:
            raise ValueError("Map RLE roundtrip failed")
        offsets.append(START+len(pool)-BASE)
        pool.extend(block)
        pool.extend(bytes(-len(pool)%4))
    if len(pool)>END-START:
        raise ValueError(f"Map graphics exceed archive by {len(pool)-(END-START)} bytes")
    out = bytearray(src)
    struct.pack_into("<30I",out,INDEX,*offsets)
    out[START:END] = pool.ljust(END-START,b"\0")
    return bytes(out)
