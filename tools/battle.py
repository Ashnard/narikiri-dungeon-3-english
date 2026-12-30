"""Attack names, battle messages and fighter names.

artes.txt holds one attack per line. Records are 20 bytes and begin with
pointers to the menu name, the name shown in battle and the description.
The field skills and the costume attacks are in tools/wardrobe.py."""
import json
import struct
import subprocess
from check_rom import ROOT
import vwf
import wardrobe

TABLE, FIRST, COUNT, SIZE = 0x741dc8, 2, 391, 20
WARDROBE = 0x7431f0
# The Japanese attack text. Nothing else uses it once the table is English.
TEXT, TEXT_END = 0x107dcc, 0x10cf24
POOL, POOL_END = 0xfd3900, 0xfd5000
CODE, HOOK = 0xfd3800, 0x167b0
MENU, NAME, LINE = 12, 140, 212
# The arte window skips the line break after a description of 36 or more bytes,
# which fills the line in Japanese. English always needs the break.
BREAK = 0xca588

# Text address, English.
MESSAGES = (
    (0x113920, "You lost the battle"),
    (0x142470, "Begone, weakling!"),
    (0x142488, "Hiding behind spells?!"),
    (0x1424a0, "Quit your cowering!"),
    (0x142d0c, "Scatter Rain"),
    (0x142e80, "Longhorn Train"),
    (0x1431d8, "Fire Breath"),
    (0x143354, "Body Press"),
    (0x14356c, "Secret Kick Combo"),
    (0x1435e0, "Force Laser"),
    (0x143794, "Fire Breath"),
    (0x1437a4, "Fire Shot"),
    (0x1438f0, "Bone Blade"),
    (0x143b9c, "Pretty Kiss"),
    (0x144fd8, "Ray"),
    (0x145874, "Got away!"),
    (0x145998, "Got away!"),
    (0x145cb0, "Aqua Cure"),
    (0x145d50, "No luck"),
    (0x145d58, "TP restored"),
    (0x145d64, "Accuracy up!"),
    (0x145d74, "Enemies stunned"),
    (0x145d7c, "HP restored"),
    (0x1465a4, "BLOOD FIGHTS BLOOD"),
    (0x1465b8, "A HEART..."),
    (0x1465c4, "...BREAKS A HEART"),
    (0x1465d4, "NO MIRACLE COMES"),
    (0x1465ec, "FOR DREAMS..."),
    (0x1465fc, "...DO NOT EXIST"),
    (0x146610, "IN THAT PLACE"),
    (0x146620, "YOU RESIST?!"),
    (0x146650, "Symphonia"),
    (0x146660, "Destiny 2"),
    (0x146670, "Eternia"),
    (0x14667c, "Destiny"),
    (0x14668c, "Phantasia"),
    (0x14669c, "Genpei Tomaden"),
    (0x1466a8, "Dragon Spirit"),
    (0x1466bc, "Sky Kid"),
    (0x1466cc, "Metro-Cross"),
    (0x1466dc, "Dragon Buster"),
    (0x1466f0, "Libble Rabble"),
    (0x146700, "Mappy"),
    (0x146958, "Festival fiasco..."),
    (0x146968, "Festival flop..."),
    (0x146978, "Festival..."),
    (0x146984, "Small success!"),
    (0x146994, "Festival success!"),
    (0x1469a4, "Fire festival triumph!"),
    (0x1469b4, "Grand fire triumph!"),
)


# The four labels under the battle ring menu. Each has eight sprites, listed as
# frame, x, y and zero. Frame 5 is the shade and frames 6 to 17 are letters,
# so the labels share out twelve tiles.
RING, RING_TILES = 0x7c1ddc, 0xd38a3c
LABELS = (("Artes",3),("Plan",3),("Items",3),("Order",3))


def ring(src, rom):
    used = 0
    for i,(label,n) in enumerate(LABELS):
        at = RING_TILES+used*32
        rom[at:at+n*32] = wardrobe.lettering(label,n*8,8,15,0)
        layout = struct.unpack_from("<I",src,RING+4*i)[0]-0x8000000
        if not 0x7c1d3c <= layout < RING:
            raise ValueError("Unexpected ring menu layout")
        left = 16-4*n
        sprites = b"".join(struct.pack("<Bbbx",6+used+j,left+8*j,0) for j in range(n))
        sprites += b"".join(struct.pack("<Bbbx",5,left-2+8*j,-1) for j in range(n))
        rom[layout:layout+32] = sprites.ljust(32,b"\0")
        used += n


def artes():
    for line in (ROOT/"artes.txt").read_text("utf8").splitlines():
        if line.startswith("#"):
            continue
        number, name, text, *menu = line.split("|")
        yield int(number), name, text, menu[0] if menu else name


# Fighter records hold a full and a compact name. tools/wardrobe.py covers the
# compact names of the 37 heroes and the 36 costumes.
FIGHTERS = 0x1000e4
HEROES, OTHERS = range(1,38), (*range(38,44),*range(80,96))
SHORT = {"Yggdrasill": "Yggdrasl", "Evil Julio": "Julio", "Evil Caro": "Caro",
         "Wada Katsu": "WadaKatsu"}
NAMED = {"ミラルド": "Mirald", "アミィ": "Ami", "コスモス": "KOS-MOS", "ギル": "Gil",
         "カイ": "Ki", "和田どん": "Wada Don", "和田かつ": "Wada Katsu", "ドルアーガ": "Druaga",
         "敵フリオ": "Evil Julio", "敵キャロ": "Evil Caro"}


def text_at(rom, pos):
    return rom[pos:rom.index(0,pos)]


def references(src, pos):
    """Words in the code and the tables that hold this text address."""
    word = struct.pack("<I",0x8000000+pos)
    found, at = [], src.find(word)
    while at >= 0:
        # Code is below the text. The song titles are in a table at D441BC.
        if at%4 == 0 and (at < 0xe0000 or 0xd441bc <= at < 0xd44280):
            found.append(at)
        at = src.find(word,at+1)
    return found


def patch(src, latin):
    original = (ROOT/"rom/narikiri3.gba").read_bytes()
    rom = bytearray(src)
    spaces = [[TEXT,TEXT_END],[POOL,POOL_END]]
    seen = {}

    def store(text):
        raw = text.encode("cp932")+b"\0"
        if raw not in seen:
            space = next(s for s in spaces if s[0]+len(raw) <= s[1])
            rom[space[0]:space[0]+len(raw)] = raw
            seen[raw] = 0x8000000+space[0]
            space[0] += len(raw)
        return seen[raw]

    rows = list(artes())
    done = {(WARDROBE-TABLE)//SIZE+i for i in wardrobe.SKILLS}
    if sorted([row[0] for row in rows]+list(done)) != list(range(FIRST,COUNT)):
        raise ValueError("Attacks are missing or listed twice")
    if any(src[POOL:POOL_END]) or any(src[CODE:CODE+0x100]):
        raise ValueError("Battle text bank occupied")
    # The old text must belong to the attack table alone.
    owned = bytearray(TEXT_END-TEXT)
    for number in range(FIRST,COUNT):
        for field in range(3):
            pos = struct.unpack_from("<I",original,TABLE+number*SIZE+field*4)[0]-0x8000000
            if TEXT <= pos < TEXT_END:
                n = len(text_at(original,pos))
                owned[pos-TEXT:pos-TEXT+n] = b"\1"*n
    if any(b and not own for b,own in zip(original[TEXT:TEXT_END],owned)):
        raise ValueError("Other text among the attack names")
    rom[TEXT:TEXT_END] = bytes(TEXT_END-TEXT)

    for number,name,text,menu in rows:
        if len(menu) > MENU or vwf.measure(name,latin) > NAME or vwf.measure(text,latin) > LINE:
            raise ValueError(f"Attack {number} is too wide")
        struct.pack_into("<3I",rom,TABLE+number*SIZE,*map(store,(menu,name,text)))
    for pos,english in MESSAGES:
        if vwf.measure(english,latin) > NAME:
            raise ValueError(f"{english} is too wide")
        sites = references(src,pos)
        if not sites:
            raise ValueError(f"{pos:x}: no reference")
        for site in sites:
            struct.pack_into("<I",rom,site,store(english))

    names = json.loads((ROOT/"speakers.json").read_text("utf8")) | NAMED
    for number in (*HEROES,*OTHERS):
        ref = FIGHTERS+number*72
        full = struct.unpack_from("<I",original,ref)[0]-0x8000000
        name = names[text_at(original,full).decode("cp932")]
        struct.pack_into("<I",rom,ref,store(name))
        if number in OTHERS:
            struct.pack_into("<I",rom,ref+4,store(SHORT.get(name,name)))

    # The glyph widths follow the dialogue code.
    widths = (ROOT/"build/vwf.bin").stat().st_size-len(latin)
    subprocess.run([ROOT/"tools/armips/armips.exe","tools/battle.asm","-equ","WIDTHS",hex(widths)],
                   cwd=ROOT, check=True)
    code = (ROOT/"build/battle.bin").read_bytes()
    if len(code) > 0x100 or src[HOOK:HOOK+4] != bytes.fromhex("f0b50f1c"):
        raise ValueError("Unexpected message centering code")
    rom[CODE:CODE+len(code)] = code
    ring(original,rom)
    if src[BREAK-2:BREAK+2] != bytes.fromhex("232802d8"):
        raise ValueError("Unexpected arte window code")
    rom[BREAK:BREAK+2] = bytes.fromhex("c046")
    rom[HOOK:HOOK+8] = struct.pack("<HHI",0x4b00,0x4718,0x8000000+CODE+1)
    return bytes(rom)
