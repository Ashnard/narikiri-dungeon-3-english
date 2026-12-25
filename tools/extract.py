"""Inventory likely text, without granting write access to candidate ranges."""
import re
import struct
from check_rom import ROOT, check


def candidates(data):
    refs = {}
    for i, (p,) in enumerate(struct.iter_unpack("<I", data)):
        if 0x08100000 <= p < 0x081d0000:
            refs.setdefault(p - 0x08000000, []).append(i * 4)
    for pos, sites in sorted(refs.items()):
        end = data.find(b"\0", pos, pos + 512)
        if end < 0:
            continue
        raw = data[pos:end]
        try:
            jp = raw.decode("cp932")
        except UnicodeError:
            continue
        # 1589f4 is a countdown with digits only.
        if (not re.search("[ぁ-ヿ一-龯ｦ-ﾟ]", jp) and pos != 0x1589f4) or re.search(r"[\x00-\x08\x0b-\x1f]", jp):
            continue
        if "\t" in jp and pos not in (0x16e9a8, 0x16ea80):
            continue
        if jp.encode("cp932") == raw:
            yield pos, sites, jp


if __name__ == "__main__":
    check()
    out = ROOT / "work/candidates.tsv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", encoding="utf8") as f:
        print("offset\trefs\tjp", file=f)
        for pos, sites, jp in candidates((ROOT / "rom/narikiri3.gba").read_bytes()):
            print(f"{pos:06x}", ",".join(f"{p:x}" for p in sites), jp.replace("\n", r"\n").replace("\t",r"\t"), sep="\t", file=f)
