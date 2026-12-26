import json
import re
import hashlib
import struct
from check_rom import ROOT, check
from version import NAME
from extract import candidates
import bps
import vwf
import speakers
import opening
import map_labels
import battle
import commands
import enemies
import joins
import hints
import library
import logo
import wardrobe
import settings
import menu_labels
import mission_menu
import mission_names
import scenes
import shop_items
import title
import town_menu


def latin_keyboard(rom):
    # Replace the initial page load with movs r0,#2 / strb r0,[r6,#0x14].
    # The grid renderer and input handler must see the same page index.
    pos = 0xd6022
    if rom[pos:pos+4] != bytes.fromhex("14203056"):
        raise ValueError("Unexpected name-entry initialization")
    return rom[:pos] + bytes.fromhex("02203075") + rom[pos+4:]


def insert(src, rows):
    out = bytearray(src)
    last = 0
    for pos, raw, replacement in sorted(rows):
        if pos < last or len(replacement) > len(raw):
            raise ValueError(f"{pos:x}: overlap or overflow by {len(replacement)-len(raw)}")
        if src[pos:pos+len(raw)+1] != raw + b"\0":
            raise ValueError(f"{pos:x}: source mismatch")
        out[pos:pos+len(raw)] = replacement.ljust(len(raw), b"\0")
        last = pos + len(raw) + 1
    return bytes(out)


def editor_labels(src):
    rows = []
    for start, end in [(0x1c2b00,0x1c2b70),(0x1c2bac,0x1c2c18),(0x1c2c60,0x1c2cb4)]:
        for kana, english in [("ｷﾘｶｴ","Page"),("ﾓﾄﾞﾙ","Back"),("ｹｯﾃｲ","Done")]:
            raw = kana.encode("cp932")
            pos = src.index(raw, start, end)
            rows.append((pos, raw, english.encode()))
    for pos, replacement in [(0x1c2a34,b"Enter a name"),(0x1000b8,b"Dream"),(0x1000c8,b"Dream")]:
        rows.append((pos,src[pos:src.index(0,pos)],replacement))
    out = bytearray(src)
    for pos,raw,value in rows:
        if len(value)>len(raw):
            raise ValueError(hex(pos))
        out[pos:pos+len(raw)] = value.ljust(len(raw), b"\0")
    return bytes(out)


# Pointers confirmed as text references: event scripts, the battle quote
# tables and literal pools. Other words matching an address may be data.
REFERENCES = (
    (0x1aaec0,0x1ab2f0), (0x1ab900,0x1ac597), (0x1b9a30,0x1b9d70),
    (0x1b1778,0x1b18c0), (0x148e88,0x1504e4), (0x16e740,0x16eccc),
    (0x1a6154,0x1a6a9c), (0x1b9e40,0x1b9f88), (0x1ba718,0x1ba948), (0x1baac0,0x1bab58),
    (0x1bae48,0x1baec0), (0x74c98c,0x74ce80), (0x1853f0,0x185410), (0xdd543c,0xdd559c), (0xdd5874,0xdd59d4),
    (0x185574,0x1856d4), (0x1858b4,0x18591c), (0x1baf18,0x1bb2f0),
    (0x1bbc6c,0x1bbd4c), (0x1bbefc,0x1bbf24), (0x1ad37c,0x1ad58c),
    (0x1a78ac,0x1a78ac), (0x1afcac,0x1afcac), (0x1afd54,0x1aff94),
    (0x185b48,0x187b94), (0x1a3ba4,0x1a4024), (0x1a85a4,0x1a85a4), (0x1a7714,0x1a7714),
    (0x1ba0b0,0x1ba0c8), (0x1b1948,0x1b4d08), (0x1b81e0,0x1b8ac0), (0xec8ae8,0xec8b50),
)
LITERALS = {0xa9340,0xab978,0xae94c,0xaeae0,0xaead4,0xaeaf0,0xaefe4,0xaf000,
            0x199870,0x19a4b4,0x1a2708,0x1a2c08,0x1a3008,0x1a4370,0x1bda10,
            0xbcd04,0xbdf08,0xc1338,0xc5ca8,0xc5cf4,0xc5d44,
            0xc5d30,0xc5db8}
# Words inside sound and graphics data that only look like text addresses.
CHANCE = {0x22cb74,0x34b5b4,0x5d4b48,0x5f670c,0x61c758,0x66321c,0x6b6690}


# Unused cartridge space for text that outgrows its slot, filled in order.
BANKS = ((0xfc3000,0xfd0000), (0xfa6000,0xfc0000), (0xfe1000,0xffff00))


def relocate(src, refs, rows, dialogue=()):
    out = bytearray(src)
    banks = iter(BANKS)
    cursor, limit = next(banks)
    for pos, raw, value in rows:
        if len(value) <= len(raw):
            continue
        sites = [p for p in refs[pos] if p not in CHANCE]
        unknown = [p for p in sites if p not in LITERALS
                   and p not in dialogue and not any(a <= p <= b for a,b in REFERENCES)]
        if not sites or unknown:
            raise ValueError(f"{pos:x}: unverified references {[hex(p) for p in unknown]}")
        if cursor+len(value) >= limit:
            cursor, limit = next(banks, (0,0))
        if cursor+len(value) >= limit or any(src[cursor:cursor+len(value)+1]):
            raise ValueError(f"{pos:x}: relocation bank occupied")
        for p in sites:
            struct.pack_into("<I",out,p,0x08000000+cursor)
        out[cursor:cursor+len(value)] = value
        cursor = (cursor+len(value)+4)&~3
    return insert(bytes(out), [row for row in rows if len(row[2])<=len(row[1])])


# Longest expected substitutions, for measuring system messages.
SAMPLES = {"%s": "Paralysis Charm", "%d": "99999"}


def check_layout(key, en, latin):
    """Two lines fit the window. Each %k wait allows two more to scroll in."""
    for i,page in enumerate(en.split("%k")):
        if page.count("\n") > (2 if i else 1):
            raise ValueError(f"{key}: too many lines before a page wait")
    # The game reads any other % as a code and swallows the next characters.
    if re.search(r"%(?![0-9]*[a-zA-Z])", en):
        raise ValueError(f"{key}: write percent as a word")
    text = en.replace("%k","")
    for code,sample in SAMPLES.items():
        text = text.replace(code,sample)
    lines = [vwf.measure(line, latin) for line in text.split("\n")]
    if max(lines) > 204:
        raise ValueError(f"{key}: dialogue width {lines}")


# Titles in the legend and tablet lists. The game reserves six pixels for
# each byte, so short text needs trailing spaces to show its last letters.
TITLES = (0x1be1a4,0x1be30c)


def title_text(key, en, latin):
    if vwf.measure(en,latin) > 96:
        raise ValueError(f"{key}: list title is wider than 96 pixels")
    return en.ljust(16)


def main():
    check()
    src = (ROOT / "rom/narikiri3.gba").read_bytes()
    latin = vwf.font(src)
    refs = {}
    corpus = {}
    for p, sites, jp in candidates(src):
        refs[p] = sites
        corpus[p] = jp
    rows = []
    markers = []
    controls = re.compile(r"%[0-9]*[a-zA-Z]|@[A-Z]")
    for key, en in json.loads((ROOT / "english.json").read_text("utf8")).items():
        pos = int(key, 16)
        jp = corpus[pos]
        check_layout(key, en, latin)
        if controls.findall(jp) != controls.findall(en) or not en.strip():
            raise ValueError(key)
        if TITLES[0] <= pos <= TITLES[1]:
            en = title_text(key, en, latin)
        raw = jp.encode("cp932")
        rows.append((pos, raw, en.encode("ascii")))
        markers.append((pos, raw, key.encode()[-len(raw):]))
    if insert(src, [(p, r, r) for p, r, _ in rows]) != src:
        raise RuntimeError("identity mismatch")
    output = ROOT / "build"
    output.mkdir(exist_ok=True)
    engine = editor_labels(speakers.patch(latin_keyboard(vwf.patch(src, latin))))
    engine = opening.patch(engine, latin)
    engine = map_labels.patch(engine)
    engine = mission_names.patch(engine)
    engine = commands.patch(engine, latin)
    engine = wardrobe.patch(engine, latin)
    engine = enemies.patch(engine)
    engine = settings.patch(engine, latin)
    engine = mission_menu.patch(engine, latin)
    engine = menu_labels.patch(engine, latin)
    engine = title.patch(engine, latin)
    engine = logo.patch(engine, latin)
    engine = town_menu.patch(engine, latin)
    engine = shop_items.patch(engine, latin)
    engine = battle.patch(engine, latin)
    engine = library.patch(engine, latin)
    engine = joins.patch(engine)
    engine = hints.patch(engine, latin)
    (output / "marker.gba").write_bytes(insert(engine, markers))
    target = relocate(engine, refs, rows, scenes.pointers(src))
    patch = bps.make(src, target)
    if bps.apply(src, patch) != target:
        raise RuntimeError("patch mismatch")
    # The other tools open the short name. The full title is the copy to play.
    for name in ("narikiri3-en", NAME):
        (output / f"{name}.bps").write_bytes(patch)
        (output / f"{name}.gba").write_bytes(target)
    print(len(rows), "entries, identity and BPS verified", hashlib.sha1(target).hexdigest())


if __name__ == "__main__":
    main()
