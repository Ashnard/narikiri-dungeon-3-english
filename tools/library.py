"""Monster book entries, team titles and team bonuses.

monsters.txt holds one enemy per line. The book's table has the text address
second in each eight-byte record. The three title windows are nine letters wide."""
import struct
from check_rom import ROOT
import battle
import vwf

BOOK, COUNT = 0x1be848, 156
# The Japanese monster text, used by the book alone.
TEXT, TEXT_END = 0x1beef4, 0x1c0554
POOL, POOL_END = 0xfd5000, 0xfd6000
LINE, CELLS = 203, 9

TITLES, BONUSES = 0x743cfc, 0x743cb0
TITLE_NAMES = """
No title|Hunters|Rivals|Heroes|Heroines|TinyTitan|Healers|Scientist|Mr. Bold
Dark Past|Hunks|'Scuse Me|Cool Crew|Grapplers|In Love?|Rich Yet?|Stubborn
Top Chefs|BloodBros|PetLovers|Windswift|Flirts|Family|Incognito|Triangle
SwordTips|StudyTips|Best Pair|One-Sided|SwordFist|Money Mad|Bow Tips|MagicTips
Wit&Twits|Lens Hunt
""".strip().replace("\n","|").split("|")
BONUS_NAMES = """
No bonus|TP Heal+|HP Heal+|Gald+|Rare Find|Item Find|Food Find|Int.+|TP Cost-
Steal+|Speed+|Appeal|Defense+|Fast Cast|Stun+|Escape+|Stamina+|Impact+|Temp. Def
""".strip().replace("\n","|").split("|")

# Literal, Japanese text, English.
OTHERS = (
    (0xb2ba4, 0x147efc, "Ride the\nstepping stone?"),
    (0xbac70, 0x147f14, "Which will you choose?"),
    # Names used in scene 469, which thanks the team that stays behind.
    (0xc512c, 0x147fd0, "everyone"),
    (0xc51d0, 0x147fd8, "Professor Raine"),
    (0xc51d8, 0x147fe8, "Claus"),
    (0xc51e0, 0x147ff8, "Kratos"),
    (0xc51e8, 0x148008, "Regal"),
    (0xc51f0, 0x148018, "Mary"),
    (0xc51f8, 0x148024, "Ras"),
)


def monsters():
    for line in (ROOT/"monsters.txt").read_text("utf8").splitlines():
        if not line.startswith("#"):
            number, *lines = line.split("|")
            yield int(number), lines


def patch(src, latin):
    original = (ROOT/"rom/narikiri3.gba").read_bytes()
    rom = bytearray(src)
    if src[TEXT:TEXT_END] != original[TEXT:TEXT_END] or any(src[POOL:POOL_END]):
        raise ValueError("Library text bank occupied")
    refs = [BOOK+i*8+4 for i in range(COUNT)]
    owned = bytearray(TEXT_END-TEXT)
    for ref in refs:
        pos = struct.unpack_from("<I",original,ref)[0]-0x8000000
        if TEXT <= pos < TEXT_END:
            n = len(battle.text_at(original,pos))
            owned[pos-TEXT:pos-TEXT+n] = b"\1"*n
    if any(b and not own for b,own in zip(original[TEXT:TEXT_END],owned)):
        raise ValueError("Other text among the monster entries")
    rom[TEXT:TEXT_END] = bytes(TEXT_END-TEXT)
    spaces, seen = [[TEXT,TEXT_END],[POOL,POOL_END]], {}

    def store(ref, text):
        raw = text.encode("cp932")+b"\0"
        if raw not in seen:
            space = next(s for s in spaces if s[0]+len(raw) <= s[1])
            rom[space[0]:space[0]+len(raw)] = raw
            seen[raw] = 0x8000000+space[0]
            space[0] += len(raw)
        struct.pack_into("<I",rom,ref,seen[raw])

    entries = dict(monsters())
    if sorted(entries) != list(range(COUNT)):
        raise ValueError("Monsters are missing")
    for number,lines in entries.items():
        if len(lines) > 2 or max(vwf.measure(line,latin) for line in lines) > LINE:
            raise ValueError(f"Monster {number} is too long")
        store(refs[number],"\n".join(lines))
    for table,names,count in ((TITLES,TITLE_NAMES,35),(BONUSES,BONUS_NAMES,19)):
        if len(names) != count or max(map(len,names)) > CELLS:
            raise ValueError("Unexpected title list")
        for i,name in enumerate(names):
            store(table+i*4,name)
    for site,pos,text in OTHERS:
        if struct.unpack_from("<I",original,site)[0] != 0x8000000+pos:
            raise ValueError(f"{site:x}: unexpected text")
        store(site,text)
    return bytes(rom)
