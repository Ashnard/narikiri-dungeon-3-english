"""Mission settings, button mapping, and suspend messages."""
import re
import struct
import vwf
from wardrobe import lettering
from opening import pack, unpack

# Boxes too narrow for English. The code sets the left cell in r1 and the width in r3.
BOXES = {
    0xda330: ("0921","0821"), 0xda334: ("0d23","0f23"),  # minimap hint, 15 letters
    0xda1ee: ("1721","1621"), 0xda1f2: ("0623","0723"),  # team name on the minimap
    0xcb6d0: ("0623","0723"),  # names on the item and arte screens
    0xcbbf4: ("0623","0723"),  # names on the team screen
    0xca290: ("0623","0723"),  # name at the top of the status screen
    0xa8cfc: ("1724","1424"), 0xa8d12: ("0623","0923"),  # name under the map cursor
}

# The arte line is printed in pieces that start on 12-pixel cells. Three spaces
# keep the next piece from wiping the last letters.
PARTY = {
    0xd2ab0: (0x1c2100,"%s"),
    0xd1cdc: (0x1c20f8," %s\n"),
    0x743cfc: (0x10d1c4,"No title"),
    0x743cb0: (0x10d014,"No bonus"),
    0xca5c4: (0x1be4c4,"TP cost %2d   "),
    0xca5c8: (0x1be4d4,"/ Element    "),
}
for i,element in enumerate(("Fire","Wind","Water","Earth","Lightning","Light","Dark","Origin")):
    PARTY[0xf1d2e0+4*i] = (0x1be4fc-4*i,element+"   ")

# The renderer concatenates all three choices in a 16-cell row.
OPTIONS = ("Manual ", "Semi ", "Auto", "Fast ", "Normal ", "Slow",
           "Free  ", "Last  ", "Near")
HELP = (
    "Control every move in battle.\nFor experienced players.",
    "Your character moves into range\nautomatically when you attack.",
    "Your party fights automatically.",
    "Choose how fast text appears.",
    "Move the camera freely while\nyour teams march.",
    "Follow the last team you selected\nwhile your teams march.",
    "Follow the team closest to an\nenemy while your teams march.",
    "Assign buttons for battle.",
    "Choose a button to switch targets.",
    "Choose a button to guard.",
    "Choose a button to attack.",
    "Choose a button to use artes.",
    "Restore the previous controls.",
    "Apply these controls.",
)
SUSPEND = (
    "%0tSaving suspend data...\n",
    "%0tDo not turn off the power.",
    "%0tSuspend data saved.%k%l",
    "%0tWarning! Loading a suspend save\n",
    "%0tdeletes it from the cartridge.%k%l",
    "%0tThanks for playing!\n",
    "%0tYou can turn off the power now.",
)
# BG tile numbers in display order. Two labels cross a tile bank boundary.
LABELS = (
    ("Battle Mode", list(range(0x245,0x24e))),
    ("Text Speed", list(range(0x24e,0x259))),
    ("Camera", [*range(0x29a,0x2a0),0x2c0]),
    ("Controls", [*range(0x259,0x260),0x280,0x281]),
)


def patch(src, latin):
    rom = bytearray(src)
    # Move each option window one tile left to fit a six-letter option
    # and two four-letter options separated by spaces.
    for site in (0xd02b6,0xd02ca,0xd02de):
        if src[site:site+6:4] != bytes((14,15)):
            raise ValueError(hex(site))
        rom[site],rom[site+4] = 13,16
    start = 0xfd1000
    pool = bytearray()
    def add(site, text):
        old = struct.unpack_from("<I",src,site)[0]-0x8000000
        if site in PARTY:
            if old != PARTY[site][0]:
                raise ValueError(hex(site))
        elif not (0x1c1cac<=old<=0x1c1f4c or 0x147254<=old<=0x14734c
                or old in (0x1c3394,0x1c33bc,0x1474f4,0x147500)):
            raise ValueError(hex(site))
        plain = text.replace("%0t","").replace("%l","").replace("%k","")
        if "%16g" in plain:
            if len(re.sub(r"%\d+g","@",plain))>23:
                raise ValueError(text)
        elif any(vwf.measure(line,latin)>208 for line in plain.splitlines()):
            raise ValueError(text)
        struct.pack_into("<I",rom,site,0x8000000+start+len(pool))
        pool.extend(text.encode("ascii")+b"\0")
        pool.extend(bytes(-len(pool)%4))
    for i,text in enumerate(OPTIONS):
        add(0xf1d494+i*4,text)
    for i,text in enumerate(HELP):
        add(0xf1d4b8+i*4,"%0t%l"+text)
    for i,text in enumerate(SUSPEND):
        add(0xa99c8+i*4,text)
    add(0xa9a04,"%0tCould not save suspend data.")
    add(0xda324,"%16g:Scroll %1g:Back %17g%18g:Team")
    add(0xda358,"%16g:Scroll %1g:Back")
    for site,(old,new) in BOXES.items():
        if src[site:site+2] != bytes.fromhex(old):
            raise ValueError(f"{site:x}: box moved")
        rom[site:site+2] = bytes.fromhex(new)
    add(0xdd24cc,"Enemies")  # name under the map cursor, in half-width kana
    add(0xafa88,"Katz")
    add(0xd083c,"Target\nGuard\nAttack\nArtes\nReset\nApply")
    for site,(_,text) in PARTY.items():
        add(site,text)
    # The second object spans the last letter of SELECT and the Auto label.
    tile = bytearray(unpack(src[0xf28e90:0xf28f14],128)[:32])
    for row in range(8):
        tile[4*row+3] = 0
    obj = pack(tile+lettering("AUTO",24,8,15,4))
    if len(obj)>0x84:
        raise ValueError("Auto hint too large")
    rom[0xf28e90:0xf28e90+len(obj)] = obj
    if len(pool)>4096 or any(src[start:start+len(pool)]):
        raise ValueError("Settings string bank occupied")
    rom[start:start+len(pool)] = pool
    base = 0xf1d8f4
    bg = src[0xf22e94:0xf22eb4]
    for label,indices in LABELS:
        n = len(indices)
        tiles = lettering(label,n*8,16,13,14,latin,bg*(2*n))
        for i,tile in enumerate(indices):
            for row in range(2):
                dst = base+(tile+32*row)*32
                offset = (i+n*row)*32
                rom[dst:dst+32] = tiles[offset:offset+32]
    return bytes(rom)
