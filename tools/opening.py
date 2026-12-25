"""Four map captions. Each occupies three 64x64 4bpp objects."""
import json
import struct
from check_rom import ROOT

TABLE = 0x74d148
SIZE = 3*64*64//2


def unpack(block, size=SIZE):
    if block[:4] != (size*256+48).to_bytes(4,"little"):
        raise ValueError("Unexpected caption compression header")
    out = bytearray()
    i = 4
    while len(out) < size:
        flag = block[i]
        i += 1
        if flag & 128:
            out.extend([block[i]] * ((flag & 127)+3))
            i += 1
        else:
            out.extend(block[i:i+flag+1])
            i += flag+1
    if len(out) != size:
        raise ValueError("Bad RLE length")
    return bytes(out)


def pack(data):
    out = bytearray((len(data)*256+48).to_bytes(4,"little"))
    i = 0
    while i < len(data):
        n = 1
        while n < 130 and i+n < len(data) and data[i+n] == data[i]:
            n += 1
        if n >= 3:
            out.extend((128+n-3, data[i]))
        else:
            while n < 128 and i+n < len(data):
                j = i+n
                if data[j:j+3] == bytes([data[j]])*3:
                    break
                n += 1
            out.append(n-1)
            out.extend(data[i:i+n])
        i += n
    return bytes(out)


def render(lines, font):
    if len(lines) not in (3,4):
        raise ValueError("Expected three or four lines")
    ink = set()
    for line, top in zip(lines, (3,19,35,51) if len(lines)==4 else (8,26,44)):
        chars = [c-32 for c in line.encode("ascii")]
        if not chars or any(c<0 or c>94 for c in chars):
            raise ValueError(line)
        width = sum(font[c] for c in chars)-1
        if width > 188:
            raise ValueError(f"Opening line is {width}px: {line}")
        left = (192-width)//2
        for c in chars:
            for y,row in enumerate(struct.unpack_from("<16H",font,96+32*c)):
                for bit in range(12):
                    if row & (1<<bit):
                        ink.add((left+bit, top+y-2))
            left += font[c]
    pixels = {(x+dx,y+dy):1 for x,y in ink for dx in (-1,0,1) for dy in (-1,0,1)}
    pixels.update(dict.fromkeys(ink,4))
    data = bytearray(SIZE)
    for (x,y),color in pixels.items():
        if not (0<=x<192 and 0<=y<64):
            raise ValueError("Caption outside sprite")
        tile = x//64*64 + y//8*8 + x%64//8
        data[tile*32+y%8*4+x%8//2] |= color << (4*(x%2))
    return bytes(data)


def patch(src, font):
    cards = json.loads((ROOT/"opening.json").read_text("utf8"))
    count,*offsets = struct.unpack_from("<6I",src,TABLE)
    if count != 5 or len(cards)!=4 or offsets[-1]!=0x3898:
        raise ValueError("Unexpected opening table")
    out = bytearray(src)
    for lines,a,b in zip(cards,offsets,offsets[1:]):
        start,end = TABLE+a,TABLE+b
        unpack(src[start:end])
        data = render(lines,font)
        block = pack(data)
        if len(block)>end-start or unpack(block)!=data:
            raise ValueError(f"Invalid caption at {start:x}: {len(block)}/{end-start}")
        out[start:end] = block.ljust(end-start,b"\0")
    return bytes(out)
