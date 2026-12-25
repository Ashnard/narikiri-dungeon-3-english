"""Generate dialogue glyphs and install the Thumb renderer in verified padding."""
import re
import struct
import subprocess
from check_rom import ROOT

BASE = 0xfc0000
PUNCT = {
    "!": [1,1,1,1,1,1,0,1,1],
    "?": [14,17,16,8,4,4,0,4,4],
    ".": [0]*7+[3,3],
    ",": [0]*7+[6,6,2,1],
    "'": [2,2,1],
    '"': [5,5,5],
    ":": [0,0,0,3,3,0,0,3,3],
    "-": [0]*5+[15],
}


def font(src):
    widths = bytearray()
    glyphs = bytearray()
    for code in range(32,127):
        p = 0xffe80 + 2*(code-32)
        a,b = src[p:p+2]
        offset = 0xddcc4 + 32*((a-129)*192+b-64)
        rows = list(struct.unpack_from("<16H",src,offset))
        if chr(code) in PUNCT:
            rows = [0,0]+PUNCT[chr(code)]
            rows += [0]*(16-len(rows))
        ink = 0
        for row in rows:
            ink |= row
        shift = (ink & -ink).bit_length()-1 if ink else 0
        width = (ink >> shift).bit_length()
        widths.append(min(12,width+1) if width else 4)
        glyphs.extend(struct.pack("<16H",*(row >> shift for row in rows)))
    return widths + bytes(1) + glyphs


def measure(text, latin):
    pixels = 0
    for token in re.findall(r"@[A-Z]|.", text):
        if len(token) == 2:
            pixels += 72  # six cells, for a name entered in kana
        elif token == "％":  # %% would be shortened by the game's formatter
            pixels += 12
        elif 32 <= ord(token) <= 126:
            pixels += latin[ord(token)-32]
        else:
            raise ValueError(f"Unsupported dialogue character {token!r}")
    return pixels


def slice_width(text):
    """Pixels available to a condition: one sprite for every two bytes."""
    return len(text)//2*12


def patch(src, latin):
    path = ROOT / "build"
    (path / "latin.bin").write_bytes(latin)
    subprocess.run([ROOT/"tools/armips/armips.exe","tools/vwf.asm","-sym","build/vwf.sym"],
                   cwd=ROOT, check=True)
    code = (path / "vwf.bin").read_bytes()
    symbols = {}
    for line in (path / "vwf.sym").read_text().splitlines():
        parts = line.split()
        if len(parts)==2 and parts[1] in ("dispatch","doublebyte","singlebyte","slice"):
            symbols[parts[1]] = int(parts[0],16)
    if not code.endswith(latin) or not code.startswith(bytes.fromhex("2278")):
        raise ValueError("Unexpected VWF assembly layout")
    if BASE + len(code) > len(src) or any(src[BASE:BASE+len(code)]):
        raise ValueError("VWF region occupied")
    out = bytearray(src)
    out[BASE:BASE+len(code)] = code
    # Save r7 and align the local frame. Load window into r5 directly.
    out[0x14f4:0x14f8] = bytes.fromhex("f0b583b0")
    out[0x14fc:0x1500] = bytes.fromhex("084d287b")
    out[0x150a:0x150c] = bytes.fromhex("0027")
    out[0x162e:0x1632] = bytes.fromhex("03b0f0bc")
    for pos,name in [(0x150c,"dispatch"),(0x1554,"doublebyte"),(0x15f8,"singlebyte"),
                     (0x21a8,"slice")]:
        out[pos:pos+8] = struct.pack("<HHI",0x4b00,0x4718,symbols[name]+1)
    return bytes(out)
