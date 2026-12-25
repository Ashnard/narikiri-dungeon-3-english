"""One unbroken run of chapter 1, from a cold boot to the town after the ruins."""
import json
import re
import sys
from check_rom import ROOT
from first_orders import route
from town_qa import run

OUT = "work/qa/chapter-run"
LAST_SITE = 0x1baec0   # pointer to the town line that ends the run
# First turns: Lloyd fights his way west and Caro puts on the Scholar costume.
# Without the costume the altar stays shut.
FIRST_TURNS = (
    "180 -;5 b;90 -;5 a;250 -;4 b;48 -;4 down;20 -;4 a;80 -;4 a;60 -;5 b;75 -;5 b;50 -;"
    "5 a;35 -;4 a;40 -;45 right;25 -;5 a;80 -;5 a;80 -;5 a;80 -;5 a;90 -;5 a;65 -;5 a;"
    "40 -;5 a;40 -;45 right;30 -;5 a;100 -;5 a;40 -;5 a;45 -;50 right;20 -;85 left;25 -;"
    "50 up;25 -;5 a;40 -;5 b;45 -;5 a;180 -;90 -;5 a;40 -;5 a;40 -;46 left;8 -;10 up;8 -;"
    "5 a;45 -;5 b;45 -;5 a;220 -;5 a;40 -;37 left;12 -;4 a;80 -;4 b;55 -;4 a;350 -;360 -;"
    "5 a;80 -;5 a;70 -;35 up;10 -;5 a;70 -;5 b;55 -;5 a;420 -;5 a;200 -;5 a;45 -;5 a;45 -;"
    "5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;"
    "45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;5 a;45 -;100 -;5 a;35 -;5 a;35 -;"
    "5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;"
    "35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;"
    "35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;"
    "35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;35 -;5 a;"
    "35 -;5 a;35 -;60 -;5 r;75 -;5 r;75 -;5 r;75 -;5 r;75 -;5 r;75 -;5 r;50 -;5 a;45 -;"
    "5 up;40 -;4 a;70 -;5 a;35 -;5 right;35 -;5 a;45 -;4 down;30 -;5 down;40 -;4 a;70 -;"
    "4 a;70 -;4 b;60 -;4 b;75 -;5 b;60 -;5 b;60 -;5 b;60 -;5 r;80 -"
)


def verify():
    """Every line read must be English, match the ROM and end in the town."""
    folder = ROOT/OUT
    rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
    script = set(json.loads((ROOT/"english.json").read_text("utf8")).values())
    log = (folder/"log.txt").read_text("utf8", errors="replace").splitlines()
    if "reached the town" not in log:
        raise ValueError("The run did not reach the town")
    if any("081ba9bc" in line for line in log):
        raise ValueError("A battle was lost and the mission restarted")
    seen = set()
    for line in log:
        match = re.match(r"(\d+) (08[0-9a-f]{6}) (.*)", line)
        if not match:
            continue
        frame, pointer, text = match.groups()
        value, offset = text.replace("|","\n"), int(pointer,16)-0x08000000
        if value not in script or not rom.startswith(value.encode("ascii")+b"\0",offset):
            raise ValueError(f"Unexpected dialogue at {frame}: {text}")
        seen.add(value)
    print(f"Reached the town. {len(seen)} distinct English strings")


if __name__ == "__main__":
    if "--verify-only" not in sys.argv:
        rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
        last = int.from_bytes(rom[LAST_SITE:LAST_SITE+4],"little")
        run("emu.py","build/narikiri3-en.gba","--out",OUT,
            "--route-str",route()+";"+FIRST_TURNS,"--frames","200000",
            "--script","tools/lua/briefing.lua","--script","tools/lua/chapter.lua",
            "--var",f"LAST_LINE={last}","--shot-every","400","--state-every","10000",
            "--timeout","3500")
    verify()
