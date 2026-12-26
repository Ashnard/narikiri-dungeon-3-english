"""Repoint the compact dialogue labels without overwriting adjacent strings."""
import json
import struct
from check_rom import ROOT

FIRST = 0xec7944
COUNT = 94
POOL = 0xfc2000
CELLS = 12
ALIASES = {0x081bdc30: "Male Katz", 0x081bdc04: "Female Katz",
           0x081bdbd8: "Scientist A", 0x081bdbac: "Scientist B"}


# The town's "Talk to" prompt, trap avoided, confusion, the one- and two-lead
# defeat messages, the castle levers, the team healing spot, and scene 469.
# The last full name lookup, 0xd668c, only checks for names already taken.
SYSTEM_NAMES = (0xa71c0, 0xa931a, 0xab968, 0xc5c88, 0xc5cc4, 0xc5ccc,
                0xb6172, 0xb8968, 0xc5200)
FULL_NAME = 0xc7b84
COMPACT_NAME = 0xc7bcc


def branch(site, target):
    """Encode a Thumb BL."""
    offset = target - site - 4
    return struct.pack("<HH", 0xf000 | offset >> 12 & 0x7ff,
                       0xf800 | offset >> 1 & 0x7ff)


def patch(rom):
    names = json.loads((ROOT / "speakers.json").read_text("utf8"))
    out = bytearray(rom)
    if rom[0xc760e:0xc7610] != b"\x08\x23":
        raise ValueError("Unexpected speaker window width instruction")
    out[0xc760e] = CELLS
    pool = bytearray()
    offsets = {}

    def point(pos, label):
        if label not in offsets:
            offsets[label] = 0x08000000 + POOL + len(pool)
            pool.extend(label.encode("cp932") + b"\0")
            pool.extend(bytes(-len(pool) % 4))
        struct.pack_into("<I", out, pos, offsets[label])

    for i in range(COUNT):
        record = FIRST + i*20
        original, compact = struct.unpack_from("<II", rom, record)
        if not all(0x081bda00 <= p < 0x081bf000 for p in (original, compact)):
            raise ValueError(f"Unexpected speaker record {record:x}")
        start = original - 0x08000000
        key = rom[start:rom.index(0,start)].decode("cp932")
        label = names[key]
        if not label or len(label) > CELLS:
            raise ValueError(label)
        point(record+4, label)
        # Name entry refuses the full name of an existing character. It compares
        # five wide letters at most, as typed. No other code reads this field.
        if len(label) <= 5 and label.isalpha():
            point(record, "".join(chr(ord(c)+0xfee0) for c in label))
        alias = struct.unpack_from("<I", rom, record+12)[0]
        if alias in ALIASES:
            point(record+12, ALIASES[alias])

    # The alternate protagonists prepend four bytes to the player's name.
    # Their 24-byte buffers also fit a five-byte prefix and the 19-byte copy.
    if rom[0xc7c68:0xc7c6c] != bytes.fromhex("9ce11b08"):
        raise ValueError("Unexpected alternate name prefix")
    point(0xc7c68, "Evil ")
    out[0xc7c4e] = 5  # movs r2,#5
    out[0xc7c54:0xc7c56] = bytes.fromhex("611d")  # adds r1,r4,#5

    # System messages ask 0x080C7B84 for the full Japanese name. Send these
    # calls to the compact-name lookup, which takes the same speaker index.
    for site in SYSTEM_NAMES:
        if rom[site:site+4] != branch(site, FULL_NAME):
            raise ValueError(f"Unexpected name lookup at {site:x}")
        out[site:site+4] = branch(site, COMPACT_NAME)

    # The two leads use editable names after the naming scene.
    for i, key in enumerate(("フリオ","キャロ")):
        point(0x741dc4+i*4, names[key])
        point(0x741dd0+i*4, names[key])
    if len(pool) > 0x1000 or any(rom[POOL:POOL+len(pool)]):
        raise ValueError("Speaker name pool unavailable")
    out[POOL:POOL+len(pool)] = pool
    return bytes(out)
