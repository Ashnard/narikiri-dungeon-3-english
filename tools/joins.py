"""Lines the game prints in two pieces.

Each piece starts on a new 12-pixel cell, which is right for Japanese but wipes
the end of an English name. Print the name and its number in one call."""
import struct

PRINT = 0x1660
# Item name and count, twice, then arte name and cost.
COUNT, COST = 0x1be654, 0x1be64c


def call(site, target):
    offset = target-site-4
    return struct.pack("<HH",0xf000|offset>>12&0x7ff,0xf800|offset>>1&0x7ff)


def words(*values):
    return struct.pack(f"<{len(values)}H",*values)


CODE = {
    # Item used on a team member. r7 item. The count goes to r2, the name to r1.
    0xcc756: words(0x1c38)+call(0xcc758,0x6614)+words(0x1c04,0x1c38)+call(0xcc760,0x65ec)
             + words(0x1c01,0x1c22,0x4810,0x46c0),
    # The same line after use. r0 name, r5 count.
    0xcc8d2: words(0x1c01,0x1c2a),
    0xcc8d8: words(0x46c0),
    # Arte used on a team member. r7 arte, sl its user.
    0xcc67a: words(0x4650,0x1c39)+call(0xcc67e,0x6e90)+words(0x1c04,0x1c38,0x2101)+call(0xcc688,0x6e3c)
             + words(0x1c01,0x1c22,0x4811,0x46c0),
}
# What the game has there: the calls and literals the new code relies on.
EXPECTED = {
    0xcc756: "381c39f748ff34f780ff124c381c39f756ff011c201c",
    0xcc8d2: "34f7c5fe",
    0xcc8d8: "291c",
    0xcc67a: "381c01213af7ddfb34f7edff144c5046391c3af700fc011c201c",
}
STRINGS = {COUNT: ("×%d","%s×%d"), COST: ("（%d）","%s (%d)")}
LITERALS = {0xcc7ac:COUNT, 0xcc8ec:COUNT, 0xcc6d8:COST}


def patch(src):
    rom = bytearray(src)
    for site,code in CODE.items():
        if src[site:site+len(code)] != bytes.fromhex(EXPECTED[site]):
            raise ValueError(f"{site:x}: unexpected code {src[site:site+len(code)].hex()}")
        rom[site:site+len(code)] = code
    for site,text in LITERALS.items():
        if struct.unpack_from("<I",src,site)[0] != 0x8000000+text:
            raise ValueError(f"{site:x}: unexpected literal")
    for pos,(old,new) in STRINGS.items():
        if src[pos:pos+8] != old.encode("cp932").ljust(8,b"\0") or len(new.encode("cp932")) > 7:
            raise ValueError(f"{pos:x}: unexpected text")
        rom[pos:pos+8] = new.encode("cp932").ljust(8,b"\0")
    return bytes(rom)
