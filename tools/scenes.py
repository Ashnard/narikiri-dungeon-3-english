"""Play dialogue scenes back to back, without playing the missions.

    python -X utf8 tools/scenes.py                 scenes with lines changed since HEAD
    python -X utf8 tools/scenes.py --lines 14fe9c  scenes that contain these entries
    python -X utf8 tools/scenes.py --scenes 79 901:5

Builds work/scenes.gba from the current build. That ROM replaces the next
mission scene with the chosen list. Every finished text page is captured in
work/qa/scenes, and each expected line must appear with the text in the ROM.
The start state, work/scenes.mss, is any state saved while the game writes
"Saving..." before a mission. Scene triggers, fights and menus are not covered.
"""
import argparse
import json
import shutil
import struct
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from check_rom import ROOT
from skill import SCRIPTS

TABLE, COUNT = 0xec69a4, 1000
PART = 40                           # scenes in one run
# These move to another map or open a menu, which leaves later scenes black.
ALONE = {0, 516}
# Many scenes end faded out, and a fight or map load would fade back in. The
# placeholder scene 999 is pointed at a script that only does that.
FADE_IN, FADE_OUT, LIT, SCRIPT = 0x12, 0x13, 999, 0xfffe00
CALL, STUB, LIST = 0xb0bca, 0xb0bf4, 0xfff000
PLAY = 0xc7b58                      # r0 scene, r1 section or -1
SAY, SECTION, LEAVE, END = {0x0f, 0x25}, 0x1f, 0x26, 0x31
OUT = ROOT/"work/qa/scenes"


def word(data, pos):
    return struct.unpack_from("<I", data, pos)[0]


def sections(data, scene):
    """Yield (section, [pointer sites]) for one scene. Section -1 has no number."""
    pos = word(data, TABLE+4*scene)-0x8000000
    section, sites = -1, []
    while (op := word(data, pos)) & 0xffff != END:
        if op & 0xffff == SECTION:
            if sites:
                yield section, sites
            section, sites = op >> 16, []
        elif op & 0xffff in SAY and 0x8000000 < word(data, pos+4) < 0x9000000:
            sites.append(pos+4)
        pos += 8
    if sites:
        yield section, sites


def ends_dark(data, scene):
    pos, dark = word(data, TABLE+4*scene)-0x8000000, False
    while (op := word(data, pos) & 0xffff) != END:
        dark = op == FADE_OUT or dark and op != FADE_IN
        pos += 8
    return dark


def pointers(src):
    """Every address in the scenes that holds a pointer to dialogue."""
    return {p for scene in range(COUNT) for _, sites in sections(src, scene) for p in sites}


def find(src, wanted):
    """Scenes that say any of the wanted original text addresses."""
    found, chosen = set(), []
    for scene in range(COUNT):
        for section, sites in sections(src, scene):
            hits = {word(src, p)-0x8000000 for p in sites} & wanted
            if hits - found:
                chosen.append((scene, section))
                found |= hits
    return chosen, wanted-found


def branch(at, to):
    offset = to-(at+4)
    return struct.pack("<HH", 0xf000 | offset >> 12 & 0x7ff, 0xf800 | offset >> 1 & 0x7ff)


def viewer(rom, chosen):
    """Send the mission scene call to a loop over the chosen list."""
    out = bytearray(rom)
    order = []
    for pair in chosen:
        order += [pair, (LIT, -1)] if ends_dark(rom, pair[0]) else [pair]
    table = b"".join(struct.pack("<ii", *pair) for pair in order)+struct.pack("<i", -1)
    script = struct.pack("<4I", FADE_IN, 0, END, 0)
    if len(set(out[LIST:LIST+len(table)]+out[SCRIPT:SCRIPT+len(script)])) != 1 or LIST+len(table) > SCRIPT:
        raise ValueError("no free space for the scene list")
    out[SCRIPT:SCRIPT+len(script)] = script
    struct.pack_into("<I", out, TABLE+4*LIT, 0x8000000+SCRIPT)
    code = struct.pack("<6H", 0xb510, 0x4c05, 0x6820, 0x2800, 0xdb04, 0x6861)
    code += branch(STUB+12, PLAY)+struct.pack("<4H", 0x3408, 0xe7f7, 0xbd10, 0)
    code += struct.pack("<I", 0x8000000+LIST)
    out[STUB:STUB+len(code)] = code
    out[LIST:LIST+len(table)] = table
    out[CALL:CALL+4] = branch(CALL, STUB)
    return bytes(out)


def changed():
    old = subprocess.run(["git", "show", "HEAD:english.json"], cwd=ROOT, check=True,
                         capture_output=True).stdout
    old, new = json.loads(old), json.loads((ROOT/"english.json").read_text("utf8"))
    return {int(k, 16) for k, v in new.items() if old.get(k) != v}


def play(src, rom, state, chosen, part):
    """Play one list in its own emulator. Return whether every page was captured."""
    out = OUT/str(part)
    expected = {}
    for scene, section in chosen:
        for site in dict(sections(src, scene))[section]:
            pos = word(rom, site)-0x8000000
            expected[pos] = rom[pos:rom.index(0, pos)]
    game = ROOT/f"work/scenes{part}.gba"
    game.write_bytes(viewer(rom, chosen))
    pages = sum(text.count(b"%k")+1 for text in expected.values())
    result = subprocess.run([sys.executable, "-X", "utf8", f"{SCRIPTS}/emu.py", str(game),
        "--out", str(out), "--state-in", str(state), "--route-str", "1 -",
        "--frames", str(2500+400*len(chosen)+400*pages),
        "--script", "tools/lua/scenes.lua", "--timeout", str(60+2*pages)],
        cwd=ROOT, capture_output=True, text=True, encoding="utf8", errors="replace")
    log = (out/"log.txt").read_text("utf8", errors="replace").splitlines()
    shown = {int(line.split()[1], 16)-0x8000000 for line in log if line.startswith("line ")}
    shots = sorted(out.glob("page*.png"))
    for i in range(0, len(shots), 40):
        subprocess.run([sys.executable, "-X", "utf8", f"{SCRIPTS}/sheet.py",
            *map(str, shots[i:i+40]), "--cols", "8", "--zoom", "1",
            "--out", str(OUT/f"sheet{part}-{i//40+1}.png")], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    unsure = [line.split()[-1] for line in log if line.startswith("no arrow")]
    if unsure:
        print(f"part {part}: these pages did not finish:", *unsure)
    missing = [pos for pos in expected if pos not in shown]
    for pos in missing:
        print(f"not shown: {pos:x}", expected[pos].decode("cp932", "replace"))
    done = result.returncode == 0 and "scenes done" in log
    if not done:
        print(result.stdout, result.stderr)
    print(f"part {part}: {len(expected)-len(missing)} of {len(expected)} lines, {len(shots)} of {pages} pages")
    return done and not missing and not unsure and len(shots) >= pages


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--lines", nargs="+")
    args.add_argument("--scenes", nargs="+", help="scene or scene:section")
    args = args.parse_args()
    src = (ROOT/"rom/narikiri3.gba").read_bytes()
    rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
    state = ROOT/"work/scenes.mss"
    if not state.exists():
        sys.exit("work/scenes.mss is missing. Save a state at \"Saving...\" before a mission.")
    if args.scenes:
        chosen = []
        for name in args.scenes:
            scene, _, section = name.partition(":")
            chosen += [(int(scene), s) for s, _ in sections(src, int(scene))
                       if not section or s == int(section)]
    else:
        wanted = {int(k, 16) for k in args.lines} if args.lines else changed()
        chosen, other = find(src, wanted)
        if other:
            print(len(other), "entries are not dialogue scenes:", *(f"{p:x}" for p in sorted(other)))
    if not chosen:
        sys.exit("no scenes to play")

    print(len(chosen), "scenes")
    if OUT.exists():
        shutil.rmtree(OUT)
    # Three of the four emulator slots, since other work shares them.
    plain = [pair for pair in chosen if pair[0] not in ALONE]
    parts = 1 if len(plain) < 6 else max(3, -(-len(plain)//PART))
    size = -(-len(plain)//parts) or 1
    lists = [plain[i:i+size] for i in range(0, len(plain), size)]
    lists += [[pair] for pair in chosen if pair[0] in ALONE]
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(lambda i: play(src, rom, state, lists[i], i+1), range(len(lists))))
    if not all(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
