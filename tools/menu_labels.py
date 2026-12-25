"""Town, deployment, team, shop and library labels in the shared menu sheet.

The sheet at SHEET is archive entry 0 (table at 0xF1D734). Entries 1 to 34 are
the LZ77 tile maps that place these cells, so every label stays in its slot."""
import struct
from map_labels import FONT
from opening import pack, unpack
from vwf import measure
from wardrobe import lettering

SHEET = 0xf1d8f4
ARCHIVE, ENTRIES = 0xf1d734, 111
POOL, POOL_END = 0xfde000, 0xfdf000
WHITE, OUTLINE = 13, 14
SIGN, SIGN_EDGE = 8, 11


def span(*runs):
    return [first+i for first,count in runs for i in range(count)]


# Tab labels sit on a two-row button. Eight-cell tabs include both borders.
TABS = (
    ("Deploy", span((0x00,7))), ("Enemies", span((0x07,6))),
    ("Spoils", span((0x0d,6))), ("Victory", span((0x13,8))),
    ("End", span((0x1b,5),(0x40,3))), ("Minimap", span((0x43,6))),
    ("Retreat", span((0x49,6))), ("Add", span((0x4f,4))),
    ("All", span((0x53,6))), ("Men", span((0x59,4))),
    ("Women", span((0x5d,3),(0x80,1))), ("Melee", span((0x81,6))),
    ("Ranged", span((0x87,6))), ("Magic", span((0x8d,4))),
    ("Air", span((0x91,4))), ("Disband", span((0x99,6))),
    ("Teams", span((0x9f,1),(0xc0,5))), ("Info", span((0xc5,6))),
    ("Artes", span((0xcb,8))), ("Items", span((0xd3,6))),
    ("Outfit", span((0x11a,4))), ("Lineup", span((0x11e,2),(0x140,4))),
    ("Tactics", span((0x144,6))), ("Status", span((0x14a,6))),
    ("Cooking", span((0x150,6))), ("Settings", span((0x156,6))),
    ("Save", span((0x15c,4))), ("Buy", span((0x18a,4))),
    ("Sell", span((0x18e,4))), ("Quit", span((0x192,4))),
    ("Make", span((0x196,4))), ("Enhance", span((0x19a,6))),
    ("Accessory", span((0x292,8))), ("Bonus", span((0x2c1,6))),
    ("Special", span((0x2cc,6))),
)
# List rows on the plain window background, drawn from the left like the kana.
ROWS = (
    ("Monster Book", span((0x1c0,10))), ("Characters", span((0x1ca,13))),
    ("Costume List", span((0x1d7,9),(0x200,1))), ("Legends", span((0x201,8))),
    ("Tablets", span((0x209,6))), ("Map Info", span((0x20f,10))),
    ("Strategy", span((0x219,7),(0x240,5))), ("Recipes", span((0x340,5))),
)
# Three-row tabs in the shops.
TALL = (("Buy", span((0x338,4))), ("Sell", span((0x33c,4))))
# Shop signs: name, tile grid, shift of the original SHOP lettering.
SIGNS = (
    ("Costume", (span((0x2d2,8)), span((0x2f2,8)), span((0x312,8))), 0),
    ("Katz", (span((0x2da,6),(0x300,2)), span((0x2fa,6),(0x320,2)),
              span((0x31a,6),(0x32a,1),(0x291,1))), -6),
    ("Maho's", (span((0x302,8)), span((0x322,8)),
                span((0x312,2),(0x30c,6))), 0),
)
# Tops of S and H, which the kana overlapped: row, first column, colors.
SHOP_TOP = ((9,18,"bbbbbbbb"), (10,17,"b88888888b"), (11,16,"b8888999888b"),
            (9,28,"bbb"), (9,35,"bbb"), (10,27,"b889b"), (10,34,"b889b"),
            (11,27,"b889b"), (11,34,"b889b"))


# Eight-pixel sprites after the tile maps: label, blocks with their widths,
# ink, outline. Labels next to a button icon start at the left.
STRIPS = (
    ("USE", ((0xf2786c,0xf278f0,32),), 15, 4, 1),
    ("CHAR", ((0xf27954,0xf279bc,32),), 15, 4, 1),
    ("PAGE", ((0xf27b5c,0xf27bbc,32),), 15, 4, 1),
    ("TURN", ((0xf27bbc,0xf27c1c,32),), 15, 4, 1),
    ("SET", ((0xf27c60,0xf27ce4,32),), 15, 4, 1),
    ("PRICE", ((0xf2877c,0xf287e0,32),), 15, 4, None),
    ("OWNED", ((0xf287e0,0xf28860,32),), 15, 4, None),
    ("LINKING", ((0xf28d50,0xf28dd0,32),(0xf28dd0,0xf28e14,16)), 15, 4, None),
    ("PT   TITLE", ((0xf290c8,0xf29148,32),(0xf29148,0xf2918c,32)), 8, 1, 1),
    ("PT   BONUS", ((0xf2918c,0xf2920c,32),(0xf2920c,0xf29240,32)), 8, 1, 1),
    ("SORT", ((0xf29708,0xf29790,32),(0xf29790,0xf297b8,32)), 15, 4, 1),
)
# Titles of the condition windows: 64x32 sprites with text in the top half.
TITLES = (("Victory",0xf292b8,0xf294e0), ("Defeat",0xf294e0,0xf29708))
# Element discs in the library: letter, block, fill, ink, halo. These are the
# letters the enemy window uses (tools/enemies.py).
DISCS = (
    ("F",0xf27ed0,0xf27fe8,13,10,14), ("A",0xf27fe8,0xf28108,6,3,4),
    ("E",0xf28108,0xf28218,1,3,2), ("W",0xf28218,0xf2832c,10,7,9),
    ("T",0xf28448,0xf2854c,7,4,5), ("L",0xf2854c,0xf28664,8,9,11),
    ("D",0xf28664,0xf2877c,15,6,8), ("O",0xf28b74,0xf28c7c,15,6,8),
)


def disc(data, letter, fill, ink, halo):
    """Clear a 24-pixel disc in a 32x32 sprite and draw a double-size letter."""
    def at(x,y):
        return (y//8*4+x//8)*32+y%8*4+x%8//2, x%2*4
    pixels = {}
    for y in range(24):
        row = [x for x in range(24) if data[at(x,y)[0]]>>at(x,y)[1]&15]
        # Pixels on the edge of the disc keep their rim color.
        for x in row:
            near = ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
            if all(0<=i<24 and 0<=j<24 and data[at(i,j)[0]]>>at(i,j)[1]&15 for i,j in near):
                pixels[x,y] = fill
    rows = [int(n,16) for n in FONT[letter]]
    width = max(rows).bit_length()
    dots = {((23-2*width)//2+2*x+i,5+2*y+j) for y,row in enumerate(rows) for x in range(width)
            if row & 1<<(width-1-x) for i in (0,1) for j in (0,1)}
    pixels.update(((x+i,y+j),halo) for x,y in dots for i in (-1,0,1) for j in (-1,0,1))
    pixels.update(dict.fromkeys(dots,ink))
    out = bytearray(data)
    for (x,y),color in pixels.items():
        pos,shift = at(x,y)
        out[pos] = out[pos] & ~(15<<shift) | color<<shift
    return bytes(out)


def sprites(src, rom, latin):
    offsets = list(struct.unpack_from(f"<{ENTRIES}I",src,ARCHIVE+4))
    pos = POOL
    def store(start, end, data):
        nonlocal pos
        unpack(src[start:end],len(data))
        block = pack(data)
        if unpack(block,len(data))!=data:
            raise ValueError(f"{start:x}: RLE roundtrip failed")
        if len(block)<=end-start:
            rom[start:end] = block.ljust(end-start,b"\0")
            return
        # Too long for its slot: move it and update the archive entry.
        entry = offsets.index(start-ARCHIVE)
        if pos+len(block)>POOL_END or any(src[pos:pos+len(block)]):
            raise ValueError("Menu sprite bank occupied")
        rom[pos:pos+len(block)] = block
        struct.pack_into("<I",rom,ARCHIVE+4+entry*4,pos-ARCHIVE)
        pos = (pos+len(block)+3)&~3
    for text,blocks,ink,edge,align in STRIPS:
        data = lettering(text,sum(b[2] for b in blocks),8,ink,edge,align=align)
        left = 0
        for start,end,width in blocks:
            store(start,end,bytes(data[left*4:(left+width)*4]))
            left += width
    for text,start,end in TITLES:
        store(start,end,bytes(lettering(text,64,16,1,5,latin,align=1))+bytes(512))
    for letter,start,end,*colors in DISCS:
        store(start,end,disc(unpack(src[start:end],512),letter,*colors))


def tab_background(cells, rows):
    """Button tiles per row: left, middle and right start at 28C, 2AC, 28F."""
    grid = []
    for row in range(rows):
        first = 0x28c if row==0 else 0x28f if row==rows-1 else 0x2ac
        for col in range(cells):
            grid.append(first+(0 if cells>=7 and col==0 else 2 if cells==8 and col==7 else 1))
    return grid


def shop_letters(pixel):
    grid = SIGNS[0][1]
    ink = {}
    for y in range(9,22):
        for x in range(16 if y>=12 else 39,62):
            color = pixel(grid[y//8][x//8],x%8,y%8)
            if color in (8,9,10,11):
                ink[x,y] = color
    for y,left,colors in SHOP_TOP:
        ink.update(((left+i,y),int(c,16)) for i,c in enumerate(colors))
    return ink


def patch(src, latin):
    rom = bytearray(src)
    def tile(i):
        return src[SHEET+i*32:SHEET+i*32+32]
    def pixel(i,x,y):
        return tile(i)[y*4+x//2]>>(x%2*4)&15
    def store(cells, data):
        for i,cell in enumerate(cells):
            rom[SHEET+cell*32:SHEET+cell*32+32] = data[i*32:i*32+32]

    def label(text, cells, rows, background, align=None):
        width = len(cells)*8
        font = latin if measure(text,latin)<=width-2 else None
        data = lettering(text,width,rows*8,WHITE,OUTLINE,font,
                         b"".join(map(tile,background)),align)
        store([cell+32*row for row in range(rows) for cell in cells],data)

    for text,cells in TABS:
        label(text,cells,2,tab_background(len(cells),2))
    for text,cells in TALL:
        label(text,cells,3,tab_background(4,3))
    for text,cells in ROWS:
        label(text,cells,2,[0x2ad]*(2*len(cells)),1)
    store(span((0x2af,3)),lettering("Gald",24,8,WHITE,OUTLINE,None,tile(0x2ad)*3))

    sprites(src,rom,latin)
    shop = shop_letters(pixel)
    for name,grid,shift in SIGNS:
        cells = [cell for row in grid for cell in row]
        colors = {(x+shift,y):c for (x,y),c in shop.items()}
        ink, left = set(), 3
        for char in name:
            rows = [int(n,16) for n in FONT[char]]
            width = max(rows).bit_length()
            ink.update((left+x,2+y) for y,row in enumerate(rows)
                       for x in range(width) if row & (1<<(width-1-x)))
            left += width+1
        colors.update({(x+i,y+j):SIGN_EDGE for x,y in ink
                       for i in (-1,0,1) for j in (-1,0,1)})
        colors.update(dict.fromkeys(ink,SIGN))
        data = bytearray(b"".join(map(tile,tab_background(8,3))))
        for (x,y),color in colors.items():
            offset = (y//8*8+x//8)*32+y%8*4+x%8//2
            shift_bits = x%2*4
            data[offset] = data[offset] & ~(15<<shift_bits) | color<<shift_bits
        # The Katz sign ends on a border tile shared by every window.
        if grid[2][7]==0x291 and data[23*32:]!=tile(0x291):
            raise ValueError("Shop sign reaches a shared tile")
        store(cells,data)
    return bytes(rom)
