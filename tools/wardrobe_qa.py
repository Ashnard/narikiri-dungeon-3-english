"""Cold boot, inspect costumes, decline a change, then equip Scholar."""
from first_orders import route
from town_qa import run

ACCESS = "180 -;5 r;65 -;5 r;65 -;5 r;65 -;5 a;45 -;5 up;40 -;4 a;70 -"
CHANGE = (
    "5 a;35 -;5 right;35 -;5 a;45 -;5 a;75 -;5 a;65 -;5 r;80 -;5 down;75 -;5 r;80 -;"
    "5 right;65 -;5 left;65 -;5 b;65 -;5 down;55 -;5 a;70 -;"
    "5 right;55 -;5 a;65 -;5 a;70 -;5 a;110 -;5 b;70 -;5 b;80 -"
)
INSPECT = "5 down;60 -;5 a;60 -;5 a;60 -;5 a;70 -;5 r;90 -"


def duration(inputs):
    return sum(int(step.split()[0]) for step in inputs.split(";"))


if __name__ == "__main__":
    start = route()+";"+ACCESS
    inputs = start+";"+CHANGE+";"+INSPECT
    samples = [0,65,180,260,380,520,585,650,780,870,935,995,1060]
    samples += [duration(CHANGE)+i for i in (0,60,125,190,255,345)]
    frames = [duration(start)+i for i in samples]
    run("emu.py","build/narikiri3-en.gba","--out","work/qa/wardrobe-en",
        "--route-str",inputs,"--shots",",".join(map(str,frames)),
        "--sheet","--smoke","--timeout","600")
