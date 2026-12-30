"""Costume roots, and a second item table with short names for the shops."""
import struct
import vwf
from speakers import branch

TABLE, COUNT, STRIDE = 0x105758, 123, 24
POOL, POOL_END = 0xfda000, 0xfde000
# The shop lists call 080065BC for a record, print its name, then print the
# price from cell 10 or 11. Their calls go to a copy of the table instead.
# The lookup is stored over the relocated Japanese text at 1C25B8.
CALLS, RECORD, CODE = (0xd1748,0xd908a), 0x65bc, 0x1c25b8
CELLS = 10
# The enhance list prints a costume mark right after the name, then a price of
# five cells from cell 10, which would cover the mark after ten letters. Prices
# under 10000 start one cell later with four cells. The code replaces the
# relocated Japanese text at 1C2EE4 ("Each team can cook once per turn").
PRICE, PRINT, PRICE_CODE, PRICE_END = 0xd90be, 0x1da8, 0x1c2ee4, 0x1c2f28

# Item number: name, description, owner. The last line of the text is derived.
ROOTS = {
    50: ("Secret Manual","A guide to Albane-style swordplay.","Cress"),
    51: ("Elven Bow","A bow worn smooth by long training.","Chester"),
    52: ("Star Mace","A healer's staff of soothing power.","Mint"),
    53: ("Pact Ring","A ring used for pacts with spirits.","Claus"),
    54: ("Elven Lore","A book written in Elvish.","Arche"),
    55: ("Chizakura","A ninja blade with a keen edge.","Suzu"),
    57: ("Lens","An energy crystal from a comet's core.","Rutee"),
    58: ("Crimson Mantle","A mantle that hints at noble birth.","Leon"),
    59: ("Silver Glasses","Glasses with an intellectual air.","Philia"),
    60: ("Berserk Arrow","A bow only an expert can handle.","Garr"),
    61: ("Self Bow","A small bow made for ease of use.","Chelsea"),
    62: ("Gold Frypan","A three-star chef's frying pan.","Mary"),
    63: ("Champion Belt","Proof of a martial arts champion.","Bruiser"),
    64: ("Lute","A minstrel's stringed instrument.","Karyl"),
    65: ("Hunter's Axe","A hand axe used for hunting.","Reid"),
    67: ("Leonoa Encyc.","The Leonoa Encyclopedia of Eternia.","Keele"),
    68: ("Orz Earring","An earring that translates speech.","Meredy"),
    69: ("Miacis Badge","Proof of membership in Shileska.","Max"),
    70: ("Aifread's Hat","A sailing hat in a pirate style.","Chat"),
    71: ("Colain's Pot","One of Celestia's seven treasures.","Ras"),
    72: ("Stormbringer","A keen blade that holds the wind.","Kyle"),
    73: ("Mjolnir","A mythic weapon, \"the crusher.\"","Loni"),
    74: ("Hope Pendant","A pendant said to work miracles.","Reala"),
    75: ("Jet Persona","An eerie mask that keeps people away.","Judas"),
    76: ("Eden's Fire","A bow with a relief of raging flame.","Nanaly"),
    77: ("Harold's Wand","\"The genius Harold's wand,\" it says...","Harold"),
    78: ("Key Crest","A crest for wearing an Exsphere.","Lloyd"),
    81: ("Unicorn Horn","A mythic horn said to cure any ill.","Raine"),
    82: ("Corrine's Bell","The bell that Corrine wore.","Sheena"),
    83: ("Chosen's Garb","Formal wear of Tethe'alla's Chosen.","Zelos"),
    84: ("Gaia Cleaver","A war axe with an earth spirit's power.","Presea"),
    85: ("Steel Shackles","Shackles worn to atone for a sin.","Regal"),
    86: ("Flamberge","A magic sword shaped like a flame.","Kratos"),
    87: ("Derris Emblem","A crest of intricate metalwork.","Dhaos"),
    88: ("Silver Ladle","A legendary tool that wakes the dead.","Lilith"),
    89: ("Celsius Tear","A crystal tear from the ice spirit.","Celsius"),
    90: ("Mascot","A mascot made to look like its owner.","Ami"),
    91: ("Sword Manual","A common guide to swordplay.","Fencer"),
    92: ("Black Belt","The belt of a ranked martial artist.","Fighter"),
    93: ("Hunter's Bow","A common bow used by hunters.","Archer"),
    94: ("Scripture","Holy writings carried by a priest.","Cleric"),
    95: ("Black Garb","Ninja gear for hiding in the dark.","Ninja"),
    96: ("Black Robe","A black robe worn by mages.","Wizard and Witch"),
    97: ("Gold Abacus","An abacus carried by merchants.","Merchant"),
    98: ("Dance Shoes","Shoes worn by a dancer.","Dancer"),
    99: ("Frying Pan","A well-used frying pan.","Chef"),
    100: ("Fox Mask","A mask worn at festivals.","Jester"),
    101: ("Stethoscope","A tool doctors use for checkups.","Doctor and Nurse"),
    102: ("Guitar","A guitar used by minstrels.","Musician"),
    103: ("Encyclopedia","A book about all sorts of things.","Scholar"),
    104: ("Mushroom","A mushroom that makes you happy.","Katz"),
    105: ("Silk Hat","A flashy silk hat.","Magician"),
    106: ("Leather Coat","A stylish leather coat.","Model"),
    107: ("Gungnir","The spear of Odin in Norse myth.","Valkyrie"),
    108: ("Drill","A drill for boring through rock.","Driller"),
    109: ("Thief's Dagger","A dagger favored by thieves.","Thief"),
    110: ("Dark Orb","A jewel filled with Dark Aurora.","Shizel"),
    111: ("Bloody Axe","A giant axe that cut down heroes.","Barbatos"),
    112: ("Miracle Pendant","A pendant said to work miracles.","Elrane"),
    113: ("Cruxis Crystal","A stone given to the mana lineage.","Yggdrasill"),
    114: ("Dragon Scale","A scale from an evil dragon.","Thanatos"),
    115: ("Tiger Pelt","A tiger fur in poor taste.","Pony"),
    116: ("Fake Fur","An imitation lion's pelt.","Klyte"),
    117: ("Drumsticks","Sticks for beating a taiko drum.","Wada Don, Katsu"),
    118: ("Excalibur","A holy sword from myth.","Gil"),
    119: ("BC Rod","Blue Crystal Rod, set with a jewel.","Ki"),
    120: ("Ether","Armor plate made of ether.","KOS-MOS"),
    121: ("RC Rod","Red Crystal Rod, set with a jewel.","Druaga"),
}
ANCIENT_KEY = ("Ancient Key","Opens the treasury door\nin the Remi Ruins.")

SHORT = {
    "Melange Gel":"MelangeGel", "Miracle Gel":"MiracleGel", "Pineapple Gel":"Pineapple", "Panacea Bottle":"Panacea",
    "Life Bottle":"LifeBottle", "Lockpick Set":"Lockpicks", "Paralysis Charm":"Para Charm",
    "Blue Talisman":"BlueTalis.", "Poison Charm":"PoisonCh.", "Freeze Charm":"FreezeCh.",
    "Elven Boots":"ElvenBoots", "Persian Boots":"CatBoots", "Krona Symbol":"KronaSym.",
    "Warrior Symbol":"War Symbol", "Mystic Symbol":"MysticSym.", "Thunder Cape":"ThunderCp.",
    "Leather Cape":"LeatherCp.", "Emerald Ring":"EmeraldRg.", "Faerie Ring":"FaerieRing",
    "Protect Ring":"ProtectRg.", "Mental Ring":"MentalRing", "Resist Ring":"ResistRing",
    "Rasheans Cloth":"Rasheans", "World of One":"WorldOfOne", "Chosen's Robe":"ChosenRobe",
    "Secret Manual":"SecretBook", "Crimson Mantle":"RedMantle", "Silver Glasses":"Glasses",
    "Berserk Arrow":"BerserkBow", "Gold Frypan":"GoldFrypan", "Champion Belt":"Champ Belt",
    "Hunter's Axe":"Hunter Axe", "Leonoa Encyc.":"Leonoa", "Orz Earring":"OrzEarring",
    "Miacis Badge":"Badge", "Aifread's Hat":"PirateHat", "Colain's Pot":"Colain Pot",
    "Stormbringer":"StormBlade", "Hope Pendant":"HopePend.", "Jet Persona":"JetPersona",
    "Eden's Fire":"EdensFire", "Harold's Wand":"HaroldWand", "Unicorn Horn":"UnicornHrn",
    "Corrine's Bell":"Bell", "Chosen's Garb":"ChosenGarb", "Gaia Cleaver":"GaiaAxe",
    "Steel Shackles":"Shackles", "Derris Emblem":"DerrisEmb.", "Silver Ladle":"SilvrLadle",
    "Celsius Tear":"IceTear", "Sword Manual":"Sword Book", "Hunter's Bow":"Hunter Bow",
    "Gold Abacus":"GoldAbacus", "Dance Shoes":"DanceShoes", "Stethoscope":"Stethscope",
    "Encyclopedia":"Encyclo.", "Leather Coat":"Coat", "Thief's Dagger":"ThiefKnife",
    "Miracle Pendant":"MiraclePdt", "Cruxis Crystal":"Cruxis", "Dragon Scale":"DragonScl.",
    "Ancient Key":"AncientKey",
}


def patch(src, latin):
    """Run after mission_menu, which translates the other item names."""
    rom = bytearray(src)
    pos = POOL
    def add(raw):
        nonlocal pos
        if pos+len(raw)>POOL_END or any(src[pos:pos+len(raw)]):
            raise ValueError("Shop item bank occupied")
        rom[pos:pos+len(raw)] = raw
        start = pos
        pos = (pos+len(raw)+3)&~3
        return 0x8000000+start

    texts = {i:(name,f"{desc}\nCostume base for {owner}.")
             for i,(name,desc,owner) in ROOTS.items()}
    texts[122] = ANCIENT_KEY
    for i,record in texts.items():
        if any(vwf.measure(line,latin)>216 for line in record[1].splitlines()) or len(record[0])>15:
            raise ValueError(record)
        for j,text in enumerate(record):
            site = TABLE+i*STRIDE+j*4
            if not 0x8105758+COUNT*STRIDE<=struct.unpack_from("<I",src,site)[0]<0x8108000:
                raise ValueError(f"Item {i} is not the original record")
            struct.pack_into("<I",rom,site,add(text.encode("ascii")+b"\0"))

    copy = bytearray(rom[TABLE:TABLE+COUNT*STRIDE])
    for i in range(1,COUNT):
        start = struct.unpack_from("<I",copy,i*STRIDE)[0]-0x8000000
        name = rom[start:rom.index(0,start)].decode("ascii")
        short = SHORT.get(name,name)
        if len(short)>CELLS:
            raise ValueError(f"No short shop name: {name}")
        if short != name:
            struct.pack_into("<I",copy,i*STRIDE,add(short.encode("ascii")+b"\0"))
    table = add(bytes(copy))
    # The original lookup with another base: r0 = table + r0*24.
    code = bytearray(src[RECORD:RECORD+20])
    if code[-4:] != struct.pack("<I",0x8000000+TABLE) or CODE%4:
        raise ValueError("Unexpected item lookup")
    code[-4:] = struct.pack("<I",table)
    rom[CODE:CODE+len(code)] = code
    for site in CALLS:
        if src[site:site+4] != branch(site,RECORD):
            raise ValueError(f"Unexpected shop lookup at {site:x}")
        rom[site:site+4] = branch(site,CODE)
    if src[PRICE:PRICE+4] != branch(PRICE,PRINT) or \
            rom.find(struct.pack("<I",0x8000000+PRICE_CODE)) >= 0:
        raise ValueError("Unexpected enhance price code")
    code = struct.pack("<10H3I",
        0x4b04,          # ldr r3,=10000
        0x429a, 0xda03,  # cmp r2,r3; bge print
        0x7901, 0x3101,  # ldrb r1,[r0,#4]; add r1,#1
        0x7101, 0x4902,  # strb r1,[r0,#4]; ldr r1,="%4d"
        0x4b03, 0x4718,  # print: ldr r3,=PRINT; bx r3
        0, 10000, add(b"%4d\0"), 0x8000001+PRINT)
    if PRICE_CODE%4 or PRICE_CODE+len(code)>PRICE_END:
        raise ValueError("No room for the enhance price code")
    rom[PRICE_CODE:PRICE_CODE+len(code)] = code
    rom[PRICE:PRICE+4] = branch(PRICE,PRICE_CODE)
    return bytes(rom)
