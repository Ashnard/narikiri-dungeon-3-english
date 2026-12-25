"""Cold-boot the opening. --speakers keeps the two default character names."""
import os
import subprocess
import sys
from check_rom import ROOT
from skill import SCRIPTS

route = "1100 -;6 start;120 -;6 a;4500 -;" + "105 -;6 a;" * 60 + "90 -"
shots = ",".join(str(5730 + 222 * n) for n in range(31))
output = "work/qa/preview"
if "--speakers" in sys.argv:
    output = "work/qa/speakers"
    a = "105 -;6 a;"
    start = "105 -;6 start;"
    route = ("1100 -;6 start;120 -;6 a;4500 -;" + a*16 + start + a + start
             + a*6 + start + a*31 + "90 -")
    shots = "5730,5952,6618,7506,7617,7728,7839,7950,8061,8172,8394,8616,8838,9060,9282,9504,9726,9948,10170,10392,10614,10836,11058,11280,11502,11724,11946"
subprocess.run([
    sys.executable, "-X", "utf8", os.path.join(SCRIPTS, "emu.py"),
    "build/narikiri3-en.gba", "--out", output,
    "--route-str", route, "--shots", shots, "--sheet", "--smoke", "--timeout", "420"
], cwd=ROOT, check=True)
