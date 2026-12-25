"""Cold boot to the ruins, then check the game script read by the dialogue loop."""
import json
import sys
from check_rom import ROOT
from town_qa import run, town_route

OUT = "work/qa/ruins"
FRAMES = [1200,2000,5750,7600,8800,11058,14000,16450,16887,17245,21905,25205,25648,25815,26055,26305,26665,26905,27295,27625,27985,28335,28505,28955,29105,29180,29255,29305,29530,29665,29795,29920,30055,30205,30370,30505,30650,30805,31005,31140,31280,31415,31565,31785,32005,32355,32455,32545]


FRAMES = sorted(set(FRAMES + [12565,12667,29375,29985,30865,30920,32015,32430]))


def route():
    lab = "5 a;240 -;" + "40 -;5 a;"*195 + "90 -;"
    ruins = "65 -;5 a;"*84 + "120 -;5 b;70 -;5 b;90 -;6 b;100 -;6 b;70 -;5 a;90 -"
    return town_route() + ";" + lab + ruins


def verify():
    folder = ROOT / OUT
    script = json.loads((ROOT / "english.json").read_text("utf8"))
    seen = set()
    logged = (folder/"log.txt").read_text("ascii").splitlines()
    duration = sum(int(s.split()[0]) for s in route().split(";"))
    if not logged or logged[-1] != f"final frame {duration}":
        raise ValueError("Incomplete emulator run")
    rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
    if route().split(";") != (folder/"route.txt").read_text().splitlines():
        raise ValueError("Wrong input route")
    for line in logged[:-1]:
        frame, pointer, text = line.split(" ",2)
        offset = int(pointer,16)-0x08000000
        if not 0 <= offset < 0x1000000:
            raise ValueError(f"Unexpected script pointer at {frame}")
        value = text.replace("|","\n")
        if not rom.startswith(value.encode("ascii")+b"\0",offset):
            raise ValueError(f"ROM disagrees with dialogue at {frame}")
        if value not in script.values():
            raise ValueError(f"Untracked dialogue at {frame}: {value}")
        seen.add(value)
    expected = {key for key in script if 0x148f14 <= int(key,16) <= 0x1496d4
                or 0x16e76c <= int(key,16) <= 0x16eb2c
                or 0x1ab328 <= int(key,16) <= 0x1ab8d4}
    expected.update(["1ab8d4","1aad20","1aad3c","1ab358","1b9c68","1ad31c",
                     "1ac598","112688","1126bc"])
    missed = sorted(key for key in expected if script[key] not in seen)
    if missed:
        raise ValueError(f"Missing scenes or lines: {missed}")
    print(f"{len(logged)-1} event reads, {len(seen)} distinct English strings")


if __name__ == "__main__":
    if "--verify-only" not in sys.argv:
        run("emu.py","build/narikiri3-en.gba","--out",OUT,"--route-str",route(),
            "--shots",",".join(map(str,FRAMES)),"--script","tools/lua/briefing.lua",
            "--sheet","--smoke","--state-out","work/first-orders.mss","--timeout","600")
    verify()
