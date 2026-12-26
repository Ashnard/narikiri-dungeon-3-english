"""Outlined mission names for the mission list and the deployment screen.

The archive holds 69 entries. The first 25 are names: two 32x16 4bpp sprites."""
import struct
from map_labels import FONT
from opening import pack, unpack

BASE, ENTRIES, START, END = 0x750a00, 69, 0x750b18, 0x752acc
OUTLINE, INK = 1, 6
# N stands for a narrow n, so "Encounter Ruins" fits.
NAMES = ("ENcouNter RuiNs","Remi Ruins B1F","Atamoni Temple","Oracle Chapel",
         "Castle Dungeon","Remi Ruins B2F","Time Drift","Despair Palace",
         "Rebirth Gate","Remi Ruins B3F","Elven Forest","Katz Village",
         "Regent's Manor","Human Ranch","Betrayal Fort","Remi Depths",
         "Magitech Lab","Flame Maze","Ice Cavern","Coliseum",
         "Time Drift 2","Ancient City","Sky Fortress","E. Rebirth Gate",
         "W. Rebirth Gate")
GLYPHS = {**FONT, "1":"2622227", "2":"e11688f", "3":"e11611e", ".":"0000001", "N":"0006555"}
WIDTHS = {" ":2, ".":1}


def render(name):
    ink, x = set(), 1
    for char in name:
        rows = [int(n,16) for n in GLYPHS[char]]
        width = WIDTHS.get(char) or max(rows).bit_length()
        for y,row in enumerate(rows, 4 if len(rows)==7 else 3):
            ink.update((x+dx,y) for dx in range(width) if row & (1<<(width-1-dx)))
        x += width+1
    if x>64:
        raise ValueError(f"Mission name needs {x} pixels: {name}")
    pixels = {(i+dx,j+dy):OUTLINE for i,j in ink for dx in (-1,0,1) for dy in (-1,0,1)}
    pixels.update(dict.fromkeys(ink,INK))
    data = bytearray(512)
    for (i,j),color in pixels.items():
        tile = i//32*8 + j//8*4 + i%32//8
        data[tile*32+j%8*4+i%8//2] |= color << (i%2*4)
    return bytes(data)


def patch(src):
    old = struct.unpack_from(f"<{ENTRIES+1}I",src,BASE)
    if old[0]!=ENTRIES or old[1]+BASE!=START or old[26]+BASE!=END:
        raise ValueError("Unexpected mission name archive")
    pool, offsets = bytearray(), []
    for name,start in zip(NAMES,old[1:]):
        unpack(src[BASE+start:END],512)
        data = render(name)
        block = pack(data)
        if unpack(block,512)!=data:
            raise ValueError("Mission name RLE roundtrip failed")
        offsets.append(START+len(pool)-BASE)
        pool += block+bytes(-len(block)%4)
    if len(pool)>END-START:
        raise ValueError(f"Mission names need {len(pool)}/{END-START} bytes")
    out = bytearray(src)
    struct.pack_into(f"<{len(NAMES)}I",out,BASE+4,*offsets)
    out[START:END] = pool.ljust(END-START,b"\0")
    return bytes(out)
