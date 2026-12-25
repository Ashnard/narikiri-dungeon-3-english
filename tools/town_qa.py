"""Cold boot to town, visit every map label, and crop a proof sheet."""
import subprocess
import sys
from pathlib import Path
from check_rom import ROOT
from skill import SCRIPTS


def run(tool, *args):
    subprocess.run([sys.executable, "-X", "utf8", Path(SCRIPTS)/tool, *args],
                   cwd=ROOT, check=True)


def town_route():
    a = "105 -;6 a;"
    start = "105 -;6 start;"
    up = "8 up;80 -;"
    opening = ("1100 -;6 start;120 -;6 a;4500 -;" + a*16 + start + a + start
               + a*7 + start + a*32 + "75 -;5 a;"*30 + "180 -;")
    # The first directions occur before the book tutorial has been dismissed.
    return opening + up*5 + "19 -;95 -;5 a;95 -;5 a;760 -;5 a;180 -;" + up*5 + "100 -"


def main():
    route = town_route()
    rom = "build/narikiri3-en.gba"
    run("emu.py",rom,"--out","work/qa/town","--route-str",route,
        "--shots","1200,7600,13500,15520,16270,16450,16535,16623,16711,16799,16887",
        "--state-out","work/town.mss","--smoke","--timeout","420")
    directions = "right down down left up up left down down down left down down up right right left"
    tour = ";".join(f"8 {key};72 -" for key in directions.split())
    run("emu.py",rom,"--out","work/qa/town-tour","--state-in","work/town.mss",
        "--route-str",tour,"--shot-every","80","--smoke")
    frames = [0,16450,16711,320,880,1280,16535,16623,80,560,1040,960,16799,400,480]
    shots = ["work/qa/town/final.png"]
    for frame in frames[1:]:
        folder = "town" if frame>15000 else "town-tour"
        shots.append(f"work/qa/{folder}/f{frame:06d}.png")
    run("sheet.py",*shots,"--crop","4,4,74,23","--cols","3","--zoom","3",
        "--out","work/qa/town-labels.png")


if __name__ == "__main__":
    main()
