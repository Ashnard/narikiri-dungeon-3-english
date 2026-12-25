"""Audit local Mesen event captures against the rebuilt ROM and English script.

Relocated text moves whenever english.json changes. Run with --record to replay
every capture on the current build before the audit."""
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from check_rom import ROOT, check
import bps
from skill import SCRIPTS

QA = ROOT/"work/qa"
NAMES = ("altar3","altar4","boss2","boss3","ll10","finalboss","finaltown")


def record(name):
    """Replay a capture's own route and starting state into <name>.new."""
    folder, fresh = QA/name, QA/(name+".new")
    state = re.search(r'^STATE_IN = "(.*)"', (folder/"_run.lua").read_text("utf8"), re.M)[1]
    subprocess.run([sys.executable,"-X","utf8",Path(SCRIPTS)/"emu.py",
                    "build/narikiri3-en.gba","--out",fresh,"--state-in",state,
                    "--route",folder/"route.txt","--script","tools/lua/briefing.lua",
                    "--smoke","--timeout","300"],cwd=ROOT,check=True,capture_output=True)


def record_all():
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(record,NAMES))
    # Replace the old evidence only once every replay has passed the audit.
    verify(".new")
    for name in NAMES:
        for file in ("log.txt","final.png"):
            (QA/(name+".new")/file).replace(QA/name/file)
        shutil.rmtree(QA/(name+".new"))


def verify(suffix=""):
    check()
    rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
    if bps.apply((ROOT/"rom/narikiri3.gba").read_bytes(),
                 (ROOT/"build/narikiri3-en.bps").read_bytes()) != rom:
        raise ValueError("Reapplied patch differs from the English ROM")
    source = json.loads((ROOT/"english.json").read_text("utf8"))
    # Each group is a separate saved-state replay. Check order within groups.
    captures = {
        "altar3": ("14994c","149928","1498f4","1498c4","149ba8"),
        "altar4": ("149b04","149aa4"),
        "boss2": ("149d14",),
        "boss3": ("149cf0","149cb0","149c84","149c6c","149c40"),
        "ll10": ("149d64",),
        "finalboss": ("149e48","14a05c","14a1a0","14a368","14a530","14a670",
                      "14a8f0","14a84c","14ab88","1ba6a4"),
        "finaltown": ("1ba670","1aae50","1aad60","1aace8","1aacbc","1bac84",
                      "174648","182370","17b46c","182a30","1bbb24"),
    }
    total = 0
    for name,keys in captures.items():
        folder = QA/(name+suffix)
        duration = sum(int(line.split()[0]) for line in (QA/name/"route.txt").read_text().splitlines())
        lines = (folder/"log.txt").read_text("ascii").splitlines()
        if lines.pop()!=f"final frame {duration}" or not (folder/"final.png").is_file():
            raise ValueError(f"Incomplete capture in {folder}")
        seen = []
        for line in lines:
            frame,ptr,value = line.split(" ",2)
            text = value.replace("|","\n")
            offset = int(ptr,16)-0x08000000
            if (text not in source.values() or not 0<=offset<len(rom)
                    or not rom.startswith(text.encode("ascii")+b"\0",offset)):
                raise ValueError(f"Unexpected dialogue in {name} at frame {frame}")
            seen.append(text)
        cursor = 0
        for key in keys:
            cursor = seen.index(source[key],cursor)+1
        total += len(seen)
    print(f"BPS verified, {total} event reads matched across {len(captures)} captures")


if __name__ == "__main__":
    if "--record" in sys.argv:
        record_all()
    verify()
