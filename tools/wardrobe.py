"""Costume menu literal references, class table, BG labels and OBJ lettering."""
import json
import struct
from check_rom import ROOT
from map_labels import FONT
from opening import pack, unpack


PROMPTS = (
    (0x1c19d0, (0xcf9c0,), "Attack   %4d\n"),
    (0x1c19e4, (0xcf9c4,), "Defense  %4d\n"),
    (0x1c19f8, (0xcf9c8,), "Intellect%4d\n"),
    (0x1c1a08, (0xcf9cc,), "Speed    %4d\n"),
    (0x1c1a2c, (0xcf9d4,), "Equipment\n"),
    (0x1c2108, (0xd2d30,), "Choose a costume for %s."),
    (0x1c2120, (0xd2d88,), "Choose a costume to inspect."),
    (0x1c213c, (0xd31fc,), "%lAlready wearing this costume.%k"),
    (0x1c2154, (0xd324c,), "%lWear this costume?"),
    (0x1c2174, (0xd3664,), "%0t%lChange costumes for\n%s and %s."),
    (0x1c219c, (0xd3644,0xd3654), "%0t%lChange costumes for %s."),
    (0x1c21c0, (0xd3674,), "%0t%lView costume stats and equipment."),
)
CLASSES = ("Mimic Mimic Fencer Fencer Fighter Fighter Archer Archer Cleric Cleric "
           "Ninja Ninja Wizard Witch Merchant Merchant Gambler Dancer Chef Chef "
           "Jester Jester Doctor Nurse Musician Musician Scholar Scholar Katz Katz "
           "Magician Model Valkyrie Driller Thief Thief").split()


def lettering(label, width, height, fg, edge, font=None, background=None, align=None):
    ink = set()
    left = 0
    for c in label:
        if font:
            i = ord(c)-32
            rows = struct.unpack_from("<16H",font,96+i*32)
            ink.update((left+x,y) for y,row in enumerate(rows) for x in range(12)
                       if row & (1<<x))
            left += font[i]
        else:
            rows = [int(n,16) for n in FONT[c]]
            w = max(rows).bit_length()
            ink.update((left+x,y) for y,row in enumerate(rows, len(rows)==7)
                       for x in range(w) if row & (1<<(w-1-x)))
            left += w+1
    xs,ys = zip(*ink)
    dx = (width-1-max(xs)-min(xs))//2 if align is None else align-min(xs)
    dy = (height-1-max(ys)-min(ys))//2
    pixels = {(x+i,y+j):edge for x,y in ink for i in (-1,0,1) for j in (-1,0,1)}
    pixels.update(dict.fromkeys(ink,fg))
    data = bytearray(background or bytes(width*height//2))
    for (x,y),color in pixels.items():
        x,y = x+dx,y+dy
        if not (0<=x<width and 0<=y<height):
            if height==8 and color==edge:
                continue
            raise ValueError(label)
        off = (y//8*(width//8)+x//8)*32+y%8*4+x%8//2
        shift = x%2*4
        data[off] = (data[off] & ~(15<<shift)) | (color<<shift)
    return data


SKILLS = {
    -114: ("Thunder Rend", "Strike twice with wide slashes."),
    -65: ("Fierce Slash", "Tackle a foe, then slash upward."),
    -10: ("Volt Thrust", "Shock a foe, then land a punch."),
    -222: ("Barrier", "Raise one ally's defense."),
    -213: ("Holy Lance", "Strike with spears of light."),
    -206: ("Resurrection", "Revive a fallen ally."),
    -198: ("Grave", "Raise stone spikes from the ground."),
    -197: ("First Aid", "Restore 20％ of one ally's HP."),
    -189: ("Aqua Edge", "Strike with a mass of water."),
    -180: ("Delta Ray", "Fire three bolts of light."),
    -169: ("Holy Song", "Boost party attack and defense."),
    -196: ("Heal", "Restore 40％ of one ally's HP."),
    10: ("Heal", "Restore 60％ of one ally's HP."),
    -160: ("Photon", "Focus light on one enemy."),
    -157: ("Revitalize", "Heal allies in the magic circle."),
    -3: ("Grave", "Raise stone spikes from the ground."),
    -207: ("Ray", "Rain beams of light on the enemy."),
    -201: ("Fireball", "Hurl a ball of fire."),
    -200: ("Ice Needles", "Fire arrows of ice."),
    -193: ("Pow Hammer", "Stun one enemy."),
    -188: ("Wind Blade", "Strike with a blade of wind."),
    -82: ("Tiger Blade", "Slash upward, then down."),
    -93: ("Inspect Eye", "View one enemy's stats."),
    -76: ("Demon Fang", "Fire a shock wave along the ground."),
    -48: ("Rover Item", "Steal an item from an enemy."),
    -6: ("Demon Fang", "Fire a shock wave along the ground."),
    0: ("Forage", "Find ingredients more often."),
    1: ("Rock Breaker", "Break rocks blocking the path."),
    2: ("Lockpick", "Unlock doors."),
    3: ("Moneybags", "Earn gald with every step."),
    4: ("Trap Dodge", "Avoid traps."),
    5: ("Night Vision", "See in the dark."),
    6: ("Heat Guard", "Block fire damage while moving."),
    7: ("Cold Guard", "Block water damage while moving."),
    13: ("Retreat", "Leave the dungeon."),
    14: ("Checkup", "Restore party HP and TP each step."),
    17: ("Vigilance", "Prevent surprise attacks."),
    11: ("Pow Hammer", "Throw a hammer to stun an enemy."),
    22: ("Whirlwind", "Spin and strike with both weapons."),
    51: ("Ray Thrust", "Throw a weapon through enemies."),
    77: ("Sonic Thrust", "Knock foes back with a thrust."),
}
for alias,original in [(-5,-188),(-4,-201),(-1,-207)]:
    SKILLS[alias] = SKILLS[original]


def patch(src, latin):
    rom = bytearray(src)
    pool = bytearray()
    addresses = {}
    start = 0xfd0000
    def point(ref, old, label):
        if struct.unpack_from("<I",src,ref)[0] != 0x8000000+old:
            raise ValueError(hex(ref))
        if label not in addresses:
            addresses[label] = 0x8000000+start+len(pool)
            pool.extend(label.encode("cp932")+b"\0")
            pool.extend(bytes(-len(pool)%4))
        struct.pack_into("<I",rom,ref,addresses[label])
    for old,refs,label in PROMPTS:
        for ref in refs:
            point(ref,old,label)
    names = json.loads((ROOT/"speakers.json").read_text("utf8"))
    for number in range(1,38):
        ref = 0x100d44+(number-44)*72
        full,compact = struct.unpack_from("<II",src,ref)
        offset = full-0x8000000
        name = names[src[offset:src.index(0,offset)].decode("cp932")]
        point(ref+4,compact-0x8000000,name)
    for i,name in enumerate(CLASSES):
        ref = 0x7bfb40+i*8
        ptr,number = struct.unpack_from("<II",src,ref)
        if number!=44+i or not 0x8112914<=ptr<=0x81129bc or len(name)>8:
            raise ValueError((name,number,hex(ptr)))
        point(ref,ptr-0x8000000,name)
        # The status screen reads a separate pair of full and compact names.
        for ref in (0x100d44+i*72,0x100d48+i*72):
            old = struct.unpack_from("<I",src,ref)[0]-0x8000000
            if not 0x101c00<=old<=0x101eb8:
                raise ValueError(hex(old))
            point(ref,old,name)
    for i,(name,desc) in SKILLS.items():
        base = 0x7431f0+i*20
        for j,label in enumerate((name,name,desc)):
            ref = base+j*4
            old = struct.unpack_from("<I",src,ref)[0]-0x8000000
            if not 0x108a00<=old<=0x10c85c:
                raise ValueError(hex(old))
            point(ref,old,label)
    if len(pool)>0x1000 or any(src[start:start+len(pool)]):
        raise ValueError("Costume string bank occupied")
    rom[start:start+len(pool)] = pool

    # Repeat the blank tab tiles. Selection is controlled by the game's palette.
    for off,n,label in [(0xf208f4,4,"Change"),(0xf20974,6,"Inspect")]:
        bg = src[0xf1fc34:0xf1fc54]*n + src[0xf22af4:0xf22b14]*n
        tiles = lettering(label,n*8,16,13,14,background=bg)
        for row in range(2):
            pos = off+row*1024
            rom[pos:pos+32*n] = tiles[row*32*n:(row+1)*32*n]

    def sprite(pos,end,data):
        unpack(src[pos:end],len(data))
        encoded = pack(data)
        if len(encoded)>end-pos:
            raise ValueError((hex(pos),len(encoded)))
        rom[pos:pos+len(encoded)] = encoded
    for pos,end,label in [(0xf298bc,0xf299a8,"Yes"),(0xf29aac,0xf29ba8,"No")]:
        sprite(pos,end,lettering(label,32,16,15,8,latin))
    lr = unpack(src[0xf278f0:0xf27954],128)
    buttons = bytearray(lr[:64])
    for row in range(8):
        buttons[35+4*row] = 0
    sprite(0xf278f0,0xf27954,buttons+bytes(64))
    sprite(0xf27a40,0xf27abc,lettering("Info",24,8,15,4)+bytes(32))
    sprite(0xf27abc,0xf27ae8,bytes(64))
    arrows = bytearray(128)
    for y in range(7):
        for x in (3+abs(y-3),16-abs(y-3)):
            for j in range(max(y-1,0),y+2):
                for i in range(x-1,x+2):
                    off = i//8*32+j*4+i%8//2
                    arrows[off] |= (15 if (i,j)==(x,y) else 4)<<((i%2)*4)
    sprite(0xf27ae8,0xf27b5c,arrows)
    sprite(0xf279bc,0xf27a40,lettering("PAGES",32,8,15,4))
    return bytes(rom)
