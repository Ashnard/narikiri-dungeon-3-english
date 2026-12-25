"""Subtle mission hints on the deployment page. An addition to the original.

A mission that is not cleared yet may add a line under the help for Teams or
Outfit. Each hint repeats a check in the mission's own code. The addresses in
the comments show where that code asks for the heroes or the costume."""
import struct
import subprocess
import vwf
from check_rom import ROOT
from speakers import branch

# The code replaces part of the old attack text, which tools/battle.py clears.
# A Thumb call reaches 4 MB, so it cannot go in the free space near the end.
CODE, CODE_END = 0x10c400, 0x10c500
TABLE, END = 0xfdf000, 0xfdf800
HOOK, ORIGINAL = 0xd5758, 0xd59dc
WIDTH = 204
TEAMS = "Organize the members to deploy."
OUTFIT = "Change your costumes."
THIEF = "A Thief could help here."
# Mission number from 0: line for Teams, line for Outfit.
COUNT = 30
HINTS = {
    0: (None, "A Scholar or Thief could help here."),  # B4072, B3EDA
    2: (None, THIEF),  # B4988
    4: (None, THIEF),  # B5CAA
    # B67D0 Reala, B68F0 Rutee, B6B16 Chester (or Cress, B6B00)
    7: ("Consider Kyle, Mary and Arche.", None),
    16: (None, THIEF),  # BAB12
    22: (None, THIEF),  # BC5D2
    23: (None, "A Fighter could help here."),  # BCC5C, also Driller
    24: ("Prepare for the cold.", None),  # BD128
    26: (None, THIEF),  # BDDC6
    27: ("Consider Genis, Farah and Meredy.", None),  # DD4D30, also Garr, Chelsea, Presea
    29: (None, THIEF),  # C02DA
}


def target_of(rom, site):
    """Where a Thumb BL goes."""
    high,low = struct.unpack_from("<HH",rom,site)
    if high>>11 != 0x1e or low>>11 != 0x1f:
        raise ValueError(f"{site:x}: not a call")
    offset = (high&0x7ff)<<12 | (low&0x7ff)<<1
    return site+4+offset-((offset&0x400000)<<1)


def text(mission, column):
    line = HINTS.get(mission,(None,None))[column]
    return line and f"%0t%l{(TEAMS,OUTFIT)[column]}\n{line}"


def patch(src, latin):
    if any(src[CODE:CODE_END]) or any(src[TABLE:END]):
        raise ValueError("Hint area occupied")
    if target_of(src,HOOK) != ORIGINAL:
        raise ValueError("Unexpected deployment menu code")
    out = bytearray(src)
    cursor = TABLE+8*COUNT
    seen = {}
    for mission in range(COUNT):
        for column in (0,1):
            line = text(mission,column)
            if not line:
                continue
            if line not in seen:
                if max(vwf.measure(s,latin) for s in line[5:].split("\n")) > WIDTH:
                    raise ValueError(f"Too wide: {line}")
                raw = line.encode("ascii")+b"\0"
                if cursor+len(raw) > END:
                    raise ValueError("Hints are too long")
                out[cursor:cursor+len(raw)] = raw
                seen[line] = 0x8000000+cursor
                cursor += len(raw)
            struct.pack_into("<I",out,TABLE+8*mission+4*column,seen[line])
    subprocess.run([ROOT/"tools/armips/armips.exe","tools/hints.asm","-equ","COUNT",str(COUNT),
                    "-equ","TABLE",hex(0x8000000+TABLE)], cwd=ROOT, check=True)
    code = (ROOT/"build/hints.bin").read_bytes()
    if len(code) > CODE_END-CODE:
        raise ValueError("Hint code is too long")
    out[CODE:CODE+len(code)] = code
    out[HOOK:HOOK+4] = branch(HOOK,CODE)
    return bytes(out)
