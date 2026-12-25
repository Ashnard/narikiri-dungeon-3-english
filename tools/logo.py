"""English title logo, drawn in the style of the original.

Entry 1 of the title archive holds two groups of 4bpp sprites: the lettering
(palette 0) and, behind it, the creature, ribbon, cream backing and the 3
(palette 1). Entry 7 holds the copyright lines. The palettes stay unchanged."""
import struct
from opening import unpack

BASE = 0x7b5888
# Left edge, first tile, width of each sprite. All are 64 pixels high.
LETTERS = ((0,0,64),(64,0x40,64),(128,0x80,32))
SCENE = ((0,0x140,64),(64,0x100,64),(128,0xc0,64),(192,0xa0,32))
CREDIT = ((0,0,64),(64,0x20,64),(128,0x40,64),(192,0x60,32))
# The lettering lies this far right of and below the scene layer.
DX, DY = 29, 12
CAP, XTOP = 14, 22      # rows of the capitals and the small letters
THREE = 5               # the 3 moves right to make room


def rows(*parts):
    """Glyph rows, each written once with a repeat count."""
    return [row for row,n in parts for _ in range(n)]


def slant(width, height, stems, strokes):
    """Straight stems plus slanted strokes (row, x, row, x, thickness)."""
    out = [[x in stems for x in range(width)] for _ in range(height)]
    for y0,x0,y1,x1,t in strokes:
        for y in range(y0,y1+1):
            left = round(x0+(x1-x0)*(y-y0)/(y1-y0))
            for x in range(max(left,0),min(left+t,width)):
                out[y][x] = True
    return ["".join(".#"[v] for v in row) for row in out]


BIG = {
    "N": (CAP, slant(12,32,{0,1,2,3,8,9,10,11},[(0,0,31,7,5)])),
    "a": (XTOP, rows((".#######.",1),("#########",4),(".....####",3),(".########",1),
                     ("#########",3),("####.####",7),("#########",4),(".########",1))),
    "r": (XTOP, rows(("###.###",1),("#######",5),("#####..",1),("####...",17))),
    "i": (CAP, rows(("####",5),("....",3),("####",24))),
    "k": (CAP, slant(10,32,{0,1,2,3},[(8,6,19,3,4),(17,3,31,6,4)])),
    "D": (CAP, rows(("########...",1),("#########..",1),("##########.",2),("###########",2),
                    ("####...####",20),("###########",2),("##########.",2),("#########..",1),("########...",1))),
    "u": (XTOP, rows(("####.####",18),("#########",4),(".########",1),("..###.###",1))),
    "n": (XTOP, rows(("###.###..",1),("########.",1),("#########",4),("####.####",18))),
    "g": (XTOP, rows((".########",1),("#########",4),("####.####",5),("#########",4),(".########",1),
                     (".....####",4),("#########",5),(".#######.",1))),
    "e": (XTOP, rows((".#######.",1),("#########",4),("####.####",5),("#########",5),
                     ("####.....",3),("#########",5),(".#######.",1))),
    "o": (XTOP, rows((".#######.",1),("#########",4),("####.####",14),("#########",4),(".#######.",1))),
}
SMALL = {
    "T": rows(("######",2),("..##..",7)),
    "a": [".###.","...##",".####","##.##","##.##",".####"],
    "l": rows(("##",9)),
    "e": [".###.","##.##","#####","##...","##..#",".###."],
    "s": [".####","##...","####.",".####","...##","####."],
    "o": rows((".###.",1),("##.##",4),(".###.",1)),
    "f": rows((".###",1),("##..",2),("####",1),("##..",5)),
    "t": rows(("##..",2),("####",1),("##..",4),(".###",1)),
    "h": rows(("##...",3),("####.",1),("##.##",5)),
    "W": rows(("##..##..##",5),(".########.",2),("..##..##..",2)),
    "r": rows(("##.##",1),("#####",1),("##...",4)),
    "d": rows(("...##",3),(".####",1),("##.##",4),(".####",1)),
}


def soften(glyph):
    """Round the ends of every stroke, like the brushed kana."""
    g = [list(row) for row in glyph]
    def cut(y):
        row = "".join(glyph[y])
        x = 0
        while x < len(row):
            if row[x] == "#":
                n = len(row[x:])-len(row[x:].lstrip("#"))
                if n >= 4:
                    g[y][x] = g[y][x+n-1] = "."
                x += n
            else:
                x += 1
    for y,row in enumerate(glyph):
        if y+1 == len(glyph) or "#" not in glyph[y+1] or y == 0 or "#" not in glyph[y-1]:
            if "#" in row:
                cut(y)
    return ["".join(row) for row in g]


def pack(data):
    """Shortest RLE: opening.pack takes every run, which can waste a byte."""
    n = len(data)
    run = [1]*n
    for i in range(n-2,-1,-1):
        if data[i] == data[i+1]:
            run[i] = min(run[i+1]+1,130)
    cost = [0]*(n+1)
    step = [None]*n
    for i in range(n-1,-1,-1):
        best = min((1+k+cost[i+k],k) for k in range(1,min(128,n-i)+1))
        step[i] = (best[1],False)
        cost[i] = best[0]
        if run[i] >= 3 and 2+cost[i+run[i]] <= cost[i]:
            step[i] = (run[i],True)
            cost[i] = 2+cost[i+run[i]]
    out = bytearray((n*256+48).to_bytes(4,"little"))
    i = 0
    while i < n:
        k,same = step[i]
        out += bytes((125+k,data[i])) if same else bytes((k-1,))+data[i:i+k]
        i += k
    return bytes(out)


def read(data, parts, height=64):
    grid = {}
    for left,first,width in parts:
        for y in range(height):
            for x in range(width):
                tile = first+y//8*(width//8)+x//8
                c = data[tile*32+y%8*4+x%8//2]>>(x%2*4)&15
                if c:
                    grid[left+x,y] = c
    return grid


def write(data, parts, grid, height=64):
    grid = dict(grid)
    for left,first,width in parts:
        for y in range(height):
            for x in range(width):
                i = first*32+(y//8*(width//8)+x//8)*32+y%8*4+x%8//2
                shift = x%2*4
                data[i] = data[i] & ~(15<<shift) | grid.pop((left+x,y),0)<<shift
    if any(grid.values()):
        raise ValueError("Logo outside its sprites")


def grow(points):
    return {(x+i,y+j) for x,y in points for i in (-1,0,1) for j in (-1,0,1)}


def place(text, left, gap, space):
    """Pixels of the big letters."""
    out = set()
    for c in text:
        if c == " ":
            left += space
            continue
        top,glyph = BIG[c]
        glyph = soften(glyph)
        out |= {(left+x,top+y) for y,row in enumerate(glyph) for x,v in enumerate(row) if v=="#"}
        left += len(glyph[0])+gap
    return out, left-gap


def shade(y):
    """Face colors of the original, from near white down to pink."""
    return 15 if y<18 else 14 if y<24 else 13 if y<28 else 12 if y<34 else 11 if y<39 else 10


def lettering(old):
    face,right = place("Narikiri Dungeon",2,2,3)
    out = {}
    outline = grow(face)
    drop = {(x,y+j) for x,y in outline for j in (1,2)}
    body = outline|drop
    # Narrow slits between strokes are filled with the shadow color.
    for x,y in list(body):
        for n in (2,3):
            if (x+n,y) in body and not any((x+i,y) in body for i in range(1,n)):
                drop |= {(x+i,y) for i in range(1,n)}
    body |= drop
    for x,y in body:            # soft edge above and below
        for j in (-1,1):
            if (x,y+j) not in body:
                inner = (x-1,y) in body and (x+1,y) in body
                out[x,y+j] = 4 if inner else 6
    out.update(dict.fromkeys(drop,1))
    out.update(dict.fromkeys(outline,2))
    for x,y in face:
        c = shade(y)
        if (x,y-1) not in face:
            c = 3
        elif (x,y+1) not in face:
            c = 4
        elif (x-1,y) not in face:
            c = 4
        elif (x+1,y) not in face:
            c = 5
        out[x,y] = c
    # Registered mark, kept from the original.
    mark = {(x,y):c for (x,y),c in old.items() if 147<=x<=155 and 41<=y<=50
            and (abs(x-151)+abs(y-45.5)) <= 6.5}
    out.update({(x+4,y):c for (x,y),c in mark.items()})
    return out


def ribbon(grid):
    """Clear the kana from the ribbon and write the English on its curve."""
    def arc(x):
        return 3+5.5*((x-111)/58)**2
    for x in range(52,171):
        column = [y for y in range(24) if (x,y) in grid and grid[x,y] != 15]
        bottom = max(y for y in column if grid[x,y] == 3)
        top = round(arc(x))
        for y in range(bottom-1):
            grid[x,y] = 0 if y<top else 5 if y==top else 6
        grid[x,bottom-1] = 3
    text = "Tales of the World"
    gap,space = 1,6
    width = sum(space if c==" " else len(SMALL[c][0])+gap for c in text)-gap
    left = 111-width//2
    ink = set()
    for c in text:
        if c == " ":
            left += space
            continue
        glyph = SMALL[c]
        base = round(arc(left+len(glyph[0])/2))+11
        ink |= {(left+x,base-len(glyph)+y) for y,row in enumerate(glyph)
                for x,v in enumerate(row) if v=="#"}
        left += len(glyph[0])+gap
    for dx,dy,c in ((-1,0,5),(0,-1,5),(1,0,3),(0,1,3),(1,1,3)):
        for x,y in ink:
            grid[x+dx,y+dy] = c
    for x,y in ink:
        grid[x,y] = 13
    return grid


def scene(old, letters):
    grid = ribbon(dict(old))
    # Lift off the 3 with its cream edge.
    todo,three = [(200,40)],set()
    while todo:
        p = todo.pop()
        if p not in three and old.get(p) in (5,6,7,10):
            three.add(p)
            todo += [(p[0]+i,p[1]+j) for i in (-1,0,1) for j in (-1,0,1)]
    three = {p:old[p] for p in grow(three) if p in old}
    for x,y in old:
        if y >= 13 and x >= 178:
            grid[x,y] = 0
    # Remove the old backing, then put the new one under the new lettering.
    for (x,y),c in old.items():
        if y >= 23 and x >= 47 or y >= 28 and x >= 29 and c == 15:
            if x < 178:
                grid[x,y] = 0
    back = grow({(x+DX,y+DY) for x,y in letters})
    for x,y in list(back):      # no slivers of forest between letters
        for n in range(2,6):
            if (x+n,y) in back:
                back |= {(x+i,y) for i in range(1,n)}
                break
    grid.update({(x+THREE,y):c for (x,y),c in three.items()})
    grid.update(dict.fromkeys(back,15))
    return grid


def credit(old, font):
    """The two illustrators' names. The copyright signs are the original's."""
    grid = {(x,y):c for (x,y),c in old.items() if y >= 19}
    sign = {(x-11,y):c for (x,y),c in old.items() if y < 19 and 11 <= x <= 22}
    ink = set()
    for left,name in ((2,"Mutsumi Inomata"),(116,"Kosuke Fujishima")):
        grid.update({(left+x,y):c for (x,y),c in sign.items()})
        left += 14
        for c in name.encode("ascii"):
            i = c-32
            for y,row in enumerate(struct.unpack_from("<16H",font,96+32*i)):
                ink |= {(left+x,y+3) for x in range(12) if row>>x&1}
            left += font[i]
    grid.update(dict.fromkeys(grow(ink),1))
    grid.update(dict.fromkeys(ink,5))
    return grid


def draw(src, font):
    """New data for archive entries 1 and 7."""
    offsets = struct.unpack_from("<9I",src,BASE+4)
    logo = bytearray(unpack(src[BASE+offsets[1]:BASE+offsets[2]],0x3000))
    letters = lettering(read(logo,LETTERS))
    back = scene(read(logo,SCENE),letters)
    write(logo,LETTERS,letters)
    write(logo,SCENE,back)
    names = bytearray(unpack(src[BASE+offsets[7]:BASE+offsets[8]],0xe00))
    write(names,CREDIT,credit(read(names,CREDIT,32),font),32)
    return {1:bytes(logo), 7:bytes(names)}


def patch(src, font):
    """Run after title.patch, whose shorter menu sprites leave room at the end
    of entry 6. The names need a little of it, so entry 7 starts earlier."""
    offsets = struct.unpack_from("<9I",src,BASE+4)
    out = bytearray(src)
    for entry,data in draw(src,font).items():
        start,end = BASE+offsets[entry],BASE+offsets[entry+1]
        block = pack(data)
        block += bytes(-len(block)%4)
        if unpack(block,len(data)) != data:
            raise ValueError(f"Title entry {entry}: bad packing")
        if entry == 7 and len(block) > end-start:
            first = end-len(block)
            if any(src[first-1:start]):
                raise ValueError("No room before the names")
            struct.pack_into("<I",out,BASE+4+4*entry,first-BASE)
            start = first
        if len(block) > end-start:
            raise ValueError(f"Title entry {entry}: {len(block)}/{end-start} bytes")
        out[start:end] = block.ljust(end-start,b"\0")
    return bytes(out)
