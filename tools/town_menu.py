"""Saving, shops, library, deployment, place names, traps and hero profiles.

Each entry is keyed by the ROM offset of its Japanese string. Every reference
must lie in SITES. The rest of the ROM may hold matching words by chance."""
import re
import struct
import vwf
from speakers import FIRST, branch

POOL, POOL_END = 0xfd6000, 0xfda000
SITES = ((0xa300,0xa400), (0xa5620,0xa5624), (0xa7000,0xaeb00), (0xc9000,0xdb200),
         (0xdd239c,0xdd23fc), (0xdd24a4,0xdd24b8), (0x1c26b4,0x1c26cc),
         (0xf1d300,0xf1d304), (0xf1d3dc,0xf1d48c), (0xf1d4f0,0xf1d50c),
         (0xf1d5d8,0xf1d704), (0xf2a40c,0xf2a444), (0xf2a5bc,0xf2a5ec))
PROFILES = 0x1c06e0

# Location names: full-width table for messages, compact table for save data.
PLACES = {
    (0x147098,0x1c1c54): "Encounter Ruins",
    (0x147084,0x1c1c48): "Remi Ruins B1",  # compact original says 1F
    (0x147074,0x1c1c38): "Atamoni Temple",
    (0x147068,0x1c1c28): "Oracle Chapel",
    (0x147058,0x1c1c18): "Castle Dungeon",
    (0x147044,0x1c1c08): "Remi Ruins B2",
    (0x147034,0x1c1bf8): "Time Drift",
    (0x147028,0x1c1be4): "Despair Palace",
    (0x14701c,): "East Rebirth Gate",
    (0x147010,): "West Rebirth Gate",
    (0x1c1bd8,): "Rebirth Gate",
    (0x146ffc,0x1c1bc8): "Remi Ruins B3",
    (0x146ff0,0x1c1bbc): "Elven Forest",
    (0x146fe0,0x1c1bb0): "Katz Village",
    (0x146fd4,0x1c1ba0): "Regent's Manor",
    (0x146fc8,0x1c1b90): "Human Ranch",
    (0x146fbc,0x1c1b80): "Betrayal Fort",
    (0x146fac,0x1c1b70): "Remi Depths",
    (0x146f9c,0x1c1b5c): "Magitech Lab",
    (0x146f90,0x1c1b4c): "Flame Maze",
    (0x146f84,0x1c1b3c): "Ice Cavern",
    (0x146f74,0x1c1b2c): "Coliseum",
    (0x146f60,0x1c1b1c): "Time Drift 2",
    (0x146f54,0x1c1b0c): "Ancient City",
    (0x146f48,0x1c1b00): "Sky Fortress",
    (0x1c1af0,): "Druaga's Tower",
}

# Eight-pixel text. The limit is the original width or the measured window.
COMPACT = {
    # Saving
    0x1c1a68: "\n     No save data",
    0x1c1c64: "At ",
    0x1c1c74: "Minacle Town",
    0x1c1c84: "Play Time%3d:0%1d",
    0x1c1c98: "Play Time%3d:%2d",
    # Shops
    0x1c1fd0: "Items   ",
    0x1c1fe0: "Amount \n",
    0x1c1ff0: "OK",
    0x1c2090: "%lGald %7d",
    0x1c20a0: "%lTotal%7d",
    0x1c3048: "%lGald %7d",
    0x1c3058: "%lTotal%7d",
    0x1c308c: "Items   ",
    0x1c309c: "OK",
    0x1c30a8: "Details",
    # Costume making and stats
    0x1c21fc: "%s made!",
    0x1c2240: "%s up %d",
    0x1c2250: "%s down %d",
    0x1c222c: "Attack",
    0x1c2220: "Defense",
    0x1c2218: "Int.",
    0x1c2210: "Speed",
    0x1c05fc: "Stat bonus\n",
    0x1c062c: "Attack     %4d\n",
    0x1c0640: "Defense    %4d\n",
    0x1c0654: "Intellect  %4d\n",
    0x1c0668: "Speed      %4d",
    # Town INFO tab for Mel and Dio, spoils, equipment and traps
    0x146b44: "Mel, Dio",
    0x1c2578: "EXP",
    0x1c2580: "Gald",
    0x1c2588: "Join",
    0x1be5ac: "Remove",
    0x1473d4: "Snare",
    0x1473c8: "Bomb",
    0x1473bc: "Poison",
    0x1473ac: "Gag Bomb",
    0x1473a4: "Done",
}

# Variable-width text, at most two lines.
DIALOGUE = {
    # Saving and loading
    0x1126d0: "The save data is damaged\nand can't be loaded.%k",
    0x1c1a44: "%0tSave your progress?",
    0x1c1a80: "%0t%lSaving...\nDo not turn off the power.",
    0x1c1aac: "%0t%lSave complete.%k",
    0x1c1ac8: "%0t%lCould not save.%k",
    # Town and mission selection
    0x146f18: "???",
    0x146f24: "Talk to %s\nor %s?",
    0x1470a8: "Choose a mission.",
    0x1c33d4: "A few days later...",
    0x1c3dd0: "Asunaro Home",
    0x1473dc: "%0tChoose a trap and where to set it.\n",
    0x147400: "%0tTraps left: %d",
    0x14744c: "The treasure chest held\n%s!",
    # Shops
    0x1c1fb8: "%0t%lBuy items.",
    0x1c1fa0: "%0t%lSell items.",
    0x1c2024: "%0t%lChoose a type of item to buy.",
    0x1c1ffc: "%0t%lChoose a type of item to sell.",
    0x1c2064: "%0tBuy how many?",
    0x1c204c: "%0tSell how many?",
    0x1c2ffc: "Buy items.",
    0x1c2fe8: "Sell items.",
    0x1c2fbc: "Combine roots and a costume\nto make a new costume.",
    0x1c2f88: "Combine a costume and an item\nto raise its stats.",
    0x1c3028: "%0tBuy how many?",
    0x1c3010: "%0tSell how many?",
    0x1c3070: "%l%0tEnhance which one?",
    0x1c30c4: "%lThis can't be enhanced further.%k",
    0x1c30fc: " (can fly)",
    0x1c310c: "%l%0t%s and %s\nmake this costume.%s",
    0x1c3130: "%l%0t%s and %s\nmake this costume.%s",
    0x1c3154: "%l%0t%s and %s\nmake this costume.%s",
    0x1c3174: "%l%0t%s. Is that all right?",
    0x1c3188: "Something like this?",
    0x1c31a0: "Looks like you're a teeny bit\nshort on gald.",
    0x1c31c8: "You guys are carrying too much.",
    0x1c31ec: "For costumes, come see Dio and Mel\nat the Costume Shop!",
    0x1c3230: "Is this all right, meow?",
    0x1c3248: "No gald, meow?\nAre you folks broke, meow?",
    0x1c3280: "Carry any more than that\nand you won't budge, meow!",
    0x1c32b4: "Please come again, meow!",
    0x1c32dc: "Will this do, maho?",
    0x1c32f4: "Oh my! You don't seem to have\nenough gald, maho.",
    0x1c3324: "Oh my! You can't carry\nany more items, maho.",
    0x1c3358: "Do come again any time, maho.",
    # Artes used from the menu
    0x1be3a8: "%0t%lNo need to use that here.%k",
    0x1be3cc: "%0t%lThe spell was snuffed out...\nMagic doesn't work here.%k",
    0x1be404: "%0t%lNot enough TP.%k",
    0x1be41c: "%0t%lEach team can use this command\nonly once per turn.%k",
    0x1be464: "%lYou feel wrapped in holy energy.%k",
    0x1be48c: "%lYou hide your presence\nfrom monsters.%k",
    0x1be4b4: "%lYou head outside.%k",
    0x1be6f8: "%0t%l????",
    0x1c0554: "%0t%lThere are no monsters here...",
    0x1c067c: "????",
    0x1c069c: "%0t%lChoose a character.",
    0x1c06c8: "You haven't met yet.%k",
    0x1c2e5c: "%0t%l????",
    # Character filters
    0x1c238c: "%0t%lShow every character.",
    0x1c2364: "%0t%lShow male characters.",
    0x1c233c: "%0t%lShow female characters.",
    0x1c2308: "%0t%lShow characters who excel\nat close combat.",
    0x1c22d4: "%0t%lShow characters who excel\nat ranged attacks.",
    0x1c22a4: "%0t%lShow characters who excel\nat magic.",
    0x1c2268: "%0t%lShow characters with special\nskills on the map.",
    # Library
    0x1c2504: "%0t%lA catalog of the costumes\nyou've made.",
    0x1c24dc: "%0t%lA guide to monsters\nyou've met or studied.",
    0x1c249c: "%0t%lShort profiles of the heroes\nyou've met.",
    0x1c2468: "%0t%lRead the stone tablets\nyou've found.",
    0x1c2424: "%0t%lFrom @B's book of legends.\nUpdated as the story unfolds.",
    0x1c23f4: "%0t%lReview the recipes\nyou've learned.",
    0x1c2548: "%0t%lMeet the Tales characters\nyou've encountered.",
    0x1c2528: "%0t%lReview your destination.",
    0x1c2d08: "%0t%lYou have no information\nabout the tablets yet.",
    0x1c2d3c: "%0t%lChoose a tablet to read.",
    0x1c2d6c: "%0t%lChoose a legend to read.",
    # Deployment
    0x1c2590: "%0t%lDeploy to the selected space-time.",
    0x1c25b8: "%0t%lView an outline\nof the selected mission.",
    0x1c25e8: "%0t%lView the victory conditions\nof the selected mission.",
    0x1c261c: "%0t%lView the monsters that appear\nin the selected mission.",
    0x1c2658: "%0t%lOrganize the members to deploy.",
    0x1c267c: "%0t%lChange the costumes\nyou're wearing.",
    0x1c26fc: "%0t%lSomeone has declined to deploy.\nPlease reorganize your teams.",
    0x1c273c: "%0t%l\"Be sure to include @G\nin a deployed team.\"",
    0x1c276c: "%0t%l\"Form one team with @B and @G,\nplus three other teams.\"",
    0x1c27a8: "%0t%l\"Put @G in a deployed team.\"",
    0x1c27d4: "%0t%l\"Put @B in a deployed team\nand leave @G on standby.\"",
    0x1c280c: "%0t%l\"This time, deploy only one team\nwith @B and @G.\"",
    0x1c2848: "%0t%l\"Form four or more teams,\nincluding @B and @G.\"",
    0x1c2880: "%0t%l\"Form two or more teams,\nincluding @B and @G.\"",
    0x1c28b8: "%0t%l\"Your teams are fixed for now.\nYou can't change them.\"",
    0x1c28f8: "%0t%l\"Be sure to include @B and @G\nin the deployed teams.\"",
    0x1c2930: "%0t%lA member vital to this mission\nis not on a team.%k%l",
    0x1c2968: "%0t%lForm two or more teams.%k%l",
    0x1c2990: "%0t%lForm four teams.%k%l",
    0x1c29b4: "%0t%lDisband every team except\n%s and %s.%k%l",
    0x1c29e4: "%0t%lForm three teams besides\n%s and %s.%k%l",
    0x1c2a14: "%0t%lReady to deploy?",
}

# Hero profiles: compact name, three lines. The series line comes last.
SERIES = {0x1c193c: "Tales of Phantasia", 0x1c16ac: "Tales of Destiny",
          0x1c1304: "Tales of Eternia", 0x1c1004: "Tales of Destiny 2",
          0x1c0d70: "Tales of Symphonia"}
HEROES = (
    ("Cress","Cress Albane, 17","Fights to save the world with friends","A kind young master of the sword"),
    ("Chester","Chester Burklight, 17","A hunter skilled with the bow","Cress's childhood friend and best pal"),
    ("Mint","Mint Adnade, 18","A healer who brings people peace","Slowly growing closer to Cress"),
    ("Claus","Claus F. Lester, 29","A lone summoner who studies spirits","So curious that he gets sidetracked"),
    ("Arche","Arche Klaine, 17","A half-elf girl skilled in magic","The troublemaker of Cress's party"),
    ("Suzu","Suzu Fujibayashi, 11","A quiet girl living as a stern ninja","Aids Cress with varied ninja arts"),
    ("Stahn","Stahn Aileron, 19","Wields a Swordian, a sword with a will","Has a strong sense of justice"),
    ("Rutee","Rutee Katrea, 18","A Swordian master who loves money","A Lens hunter along with Mary"),
    ("Leon","Leon Magnus, 16","A gifted swordsman with a Swordian","Cold, yet he shows a kinder side..."),
    ("Philia","Philia Felice, 19","A gentle master of a Swordian","A priest who studies ancient cultures"),
    ("Garr","Garr Kelvin, 23","A young king with broad knowledge","Master of the bow and a Swordian"),
    ("Chelsea","Chelsea Torn, 14","Granddaughter of Alba, bow legend","Adores Garr like a sweetheart"),
    ("Mary","Mary Argent, 24","A warrior troubled by lost memories","A Lens hunter along with Rutee"),
    ("Bruiser","Bruiser Khang, 39","A fighter who trusts only his fists","That is the secret of his popularity"),
    ("Karyl","Karyl Sheeden, 26","A minstrel, but only as a disguise","Why does he hide who he is...?"),
    ("Reid","Reid Hershel, 18","Born with superb sword skills","Met Meredy and set out to save all"),
    ("Farah","Farah Oersted, 17","Always with her old friend Reid","Can't ignore anyone in trouble"),
    ("Keele","Keele Zeibel, 17","A bright scholar of Craymel artes","Childhood friend of Reid and Farah"),
    ("Meredy","A girl with a harsh fate, 16","Travels with Reid to save the world","Great friends with her pet, Quickie"),
    ("Max","Giant rebel leader, 38","Clumsy, but kind at heart","Endlessly strong and sturdy"),
    ("Chat","Heir of the pirate Aifread, 12","An expert with all sorts of gadgets","Afraid of furry animals like Quickie"),
    ("Ras","Rassius Fomalhaut, 25","A mysterious traveling merchant","A superb sword, maybe once a knight"),
    ("Kyle","Kyle Dunamis, 15","The son of Stahn and Rutee","Met Reala and seeks to be a hero"),
    ("Loni","Loni Dunamis, 23","Raised in the orphanage Rutee runs","Kyle's old friend and big brother"),
    ("Reala","A mysterious girl seeking a true hero","Her fated meeting with Kyle begins","a conflict that engulfs the world"),
    ("Judas","A masked man with a traitor's name","Carries the Swordian Chaltier","His eyes watch over a friend's son"),
    ("Nanaly","Nanaly Fletch, 19","Caring, like everyone's big sister","An archer oddly good at joint locks"),
    ("Harold","Harold Berselius, 23","A genius scientist, as all agree","Impossible is not in her dictionary"),
    ("Lloyd","Lloyd Irving, 17","Dual swordsman raised by a dwarf","Travels to regenerate the world"),
    ("Genis","Genis Sage, 12","A mage who looks up to his pal Lloyd","Travels to regenerate the world"),
    ("Colette","Colette Brunel, 16","Childhood friend of Lloyd and Genis","The Chosen of world regeneration"),
    ("Raine","Raine Sage, 23","Lloyd's teacher and Genis's sister","Ruins bring out her other side"),
    ("Sheena","Sheena Fujibayashi, 19","An assassin sent after Colette","Uses seals and pacts with spirits"),
    ("Zelos","Zelos Wilder, 22","The Chosen who is Colette's equal","A flirt and a joker on the surface..."),
    ("Presea","Presea Combatir","A sad avenger seeking a killer","A victim of Exsphere experiments"),
    ("Regal","Regal Bryant, 33","A martial artist who fights with kicks","Shackled for taking his love's life"),
    ("Kratos","Kratos Aurion","A mercenary guarding Colette","Calm, cool and superb with a sword"),
)


# The town INFO tab holds eight cells. Its name lookup ends in a call to
# 080C7BCC with the speaker number. The replacement checks two long names first.
# It is stored over the relocated Japanese text at 1C2590 to stay in BL range.
INFO_CALL, NAME_LOOKUP, INFO_CODE = 0xa562e, 0xc7bcc, 0x1c2590
INFO_NAMES = {"Dr. White": "Dr.White", "Dr. Brown": "Dr.Brown"}


def info_names(src, rom, add):
    """Install: number 45 or 46 returns a short name, others use the lookup."""
    if rom[INFO_CALL:INFO_CALL+4] != branch(INFO_CALL,NAME_LOOKUP):
        raise ValueError("Unexpected INFO name lookup")
    names = [src_name(rom,i) for i in (45,46)]
    if names != list(INFO_NAMES):
        raise ValueError(names)
    code = struct.pack("<10H3I",
        0x282d, 0xd003,  # cmp r0,#45; beq first
        0x282e, 0xd003,  # cmp r0,#46; beq second
        0x4b02, 0x4718,  # ldr r3,lookup; bx r3
        0x4802, 0x4770,  # first: ldr r0,name; bx lr
        0x4802, 0x4770,  # second: ldr r0,name; bx lr
        0x8000001+NAME_LOOKUP, *map(add,INFO_NAMES.values()))
    rom[INFO_CODE:INFO_CODE+len(code)] = code
    rom[INFO_CALL:INFO_CALL+4] = branch(INFO_CALL,INFO_CODE)


def src_name(rom, number):
    start = struct.unpack_from("<I",rom,FIRST+number*20+4)[0]-0x8000000
    return rom[start:rom.index(0,start)].decode("ascii")


def entries(src):
    """Yield Japanese offset, English text and whether it is compact."""
    for offsets,name in PLACES.items():
        for offset in offsets:
            yield offset, name, True
    for offset,text in COMPACT.items():
        yield offset, text, True
    for offset,text in DIALOGUE.items():
        yield offset, text, False


def controls(text):
    # %h and byte 12 switch between kana sets and do nothing to ASCII.
    return re.findall(r"%[0-9]*[a-gi-zA-Z]|@[A-Z]", text)


def fits(text, latin):
    sample = text.replace("%s","Chosen's Robe").replace("%d","99").replace("@B","Frio").replace("@G","Caro")
    sample = re.sub(r"%(0t|l|k)","",sample)
    lines = sample.split("\n")
    return len(lines)<=2 and max(vwf.measure(line,latin) for line in lines)<=216


def patch(src, latin):
    rom = bytearray(src)
    pos = POOL
    placed = {}
    def add(text):
        nonlocal pos
        if text not in placed:
            raw = text.encode("ascii")+b"\0"
            if pos+len(raw)>POOL_END or any(src[pos:pos+len(raw)]):
                raise ValueError("Town text bank occupied")
            rom[pos:pos+len(raw)] = raw
            placed[text] = 0x8000000+pos
            pos = (pos+len(raw)+3)&~3
        return placed[text]

    words = {}
    for low,high in SITES:
        for site in range(low,high,4):
            words.setdefault(struct.unpack_from("<I",src,site)[0],[]).append(site)
    for offset,text,compact in entries(src):
        jp = src[offset:src.index(0,offset)].decode("cp932")
        sites = words.get(0x8000000+offset)
        if not sites or src[offset-1]:
            raise ValueError(f"{offset:x}: no verified reference")
        if controls(jp)!=controls(text):
            raise ValueError(f"{offset:x}: controls {controls(jp)}")
        if not compact and not fits(text,latin):
            raise ValueError(f"{offset:x}: too wide")
        for site in sites:
            struct.pack_into("<I",rom,site,add(text))

    for i,(name,*lines) in enumerate(HEROES):
        record = PROFILES+i*24
        fields = struct.unpack_from("<5I",src,record)
        if fields[4]-0x8000000 not in SERIES or not all(0x81c0a00<=p<0x81c1a00 for p in fields):
            raise ValueError(f"{record:x}: unexpected profile")
        for line in lines:
            if vwf.measure(line,latin)>216:
                raise ValueError(line)
        series = f"({SERIES[fields[4]-0x8000000]})"
        series = " "*((216-vwf.measure(series,latin))//vwf.measure(" ",latin))+series
        for j,text in enumerate((name,*lines,series)):
            struct.pack_into("<I",rom,record+j*4,add(text))
    info_names(src,rom,add)
    return bytes(rom)
