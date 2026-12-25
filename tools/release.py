"""Build, test, patch, verify and zip a release: python -X utf8 tools/release.py 1.0

The files go to release/. Nothing is published.
"""
import hashlib
import re
import subprocess
import sys
import zipfile
import zlib
from pathlib import Path
import bps

ROOT = Path(__file__).resolve().parents[1]
TITLE = "Tales of the World - Narikiri Dungeon 3"


def main(version):
    if not re.fullmatch(r"\d+\.\d+",version):
        sys.exit("The version must look like 1.0")
    for tool in ("check.py","test_insert.py"):
        subprocess.run([sys.executable,"-X","utf8",f"tools/{tool}"],cwd=ROOT,check=True)
    source = (ROOT/"rom/narikiri3.gba").read_bytes()
    built = (ROOT/"build/narikiri3-en.gba").read_bytes()
    readme = (ROOT/"README.md").read_text(encoding="utf-8")
    for data in (source,built):
        for value in (f"{zlib.crc32(data):08X}",hashlib.sha1(data).hexdigest().upper()):
            if value not in readme:
                sys.exit(f"README.md does not list {value}")
    if f"(v{version})" not in readme:
        sys.exit(f"README.md is not about v{version}")
    # The pictures are not in the zip, so its readme leaves them out.
    packed = re.sub(r"## Screenshots\n.*?(?=## )","",readme,flags=re.S)
    if "docs/screenshots" in packed:
        sys.exit("The packed readme still shows pictures")
    out = ROOT/"release"
    out.mkdir(exist_ok=True)
    name = f"{TITLE} (Eng) (v{version})"
    patch = out/f"{name}.bps"
    patch.write_bytes((ROOT/"build/narikiri3-en.bps").read_bytes())
    archive = out/f"{name}.zip"
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
        z.write(patch,patch.name)
        z.writestr("README.md",packed)
        z.write(ROOT/"LICENSE","LICENSE")
    with zipfile.ZipFile(archive) as z:
        if bps.apply(source,z.read(patch.name))!=built:
            sys.exit("The packed patch does not rebuild the game")
    for path in (patch,archive):
        print(path.name,path.stat().st_size,hashlib.sha1(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    if len(sys.argv)!=2:
        sys.exit(__doc__)
    main(sys.argv[1])
