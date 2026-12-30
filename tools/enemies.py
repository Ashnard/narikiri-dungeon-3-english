"""Enemy names shown in battle.

212 records of 56 bytes. The first word points at the compact name, which has
room for nine eight-pixel letters. The enemy data window marks each element
with one cell, originally a kanji."""
import struct
from elements import BATTLE_COLORS, ICONS
from opening import pack, unpack

BASE, SIZE = 0x1021ac, 0x38
POOL, POOL_END = 0xfe0000, 0xfe1000
WIDTH = 9
ELEMENTS = 0x7c1926
# Background 440, archive entries 282 (8bpp tiles) and 284 (tile map).
TILES, TILES_END, MAP = 0xd86384, 0xd882a8, 0xd882e8 + 4
WEAK = 0x16a18
NAMES = """
None|Night Fly|K. Bear|Egg Bear|Grizzly|KillerBee|T. Needle|Hornet
S.Carrier|Death|MegaDeath|Firebird|Phoenix|Gallows|Seaspin|Owlfish
NightFlyr|FireFlyer|Bullfrog|G. Spider|Tarantula|Aranea|Poltergst|Buffalo
F. Horns|IronGolem|M. Golem|Harpy|F. Magic|B. Keeper|Rock Hawk|Wood Hawk
Fieldhawk|Hopper|Firebug|DeadlyBug|Slime|Orc Jelly|P. Knight|Manticore
Garou|Medusa|Lamia|Troll|Ogre|BeastOgre|Sea Slug|B. Sucker
B. Snatch|Ice Tiger|Scorpion|N. Shell|Starfish|SuperStar|Tallman|Lakamar
Poas|WillOWisp|NightRaid|Direwolf|Hellhound|Wyvern|Drake|Hellkite
R. Sickle|AirSlicer|Carvadole|Skeleton|Dgn Tooth|S.Servant|Rapid Rbt|Seahorse
S.Lobster|Kraken|Ghoul|Undead|Wight|Archer|G.Shooter|A.Shooter
E.Shooter|Yoichi|Macho|E.Puncher|God Hand|Grappler|Fist King|Battler
G.Battler|A.Battler|F.Battler|R.Battler|Soldier|E. Guard|Hvy Guard|DarkGuard
Lt. Guard|Witch|RockWitch|AquaWitch|Lt. Witch|F. Witch|Wizard|Wind Mage
Necro|FlameMage|Lt. Mage|Fake|Pandora|Tamatebox|F. Sword|AquaSword
RockSword|WindSword|T. Sword|DarkSword|Lt. Sword|L. Sword|P. Toad|B. Knight
PinkHoppr|F. Dragon|Triton|Aqua Spin|Evil Star|Venom|Kick Frog|King Frog
RScissors|R.Pudding|Spirit|Octoslime|Br. Golem|Red Roper|AC Roper|Blu Roper
Grn Roper|Culprit|Criminal|WoodsWorm|Trop Worm|Mountworm|Bigfoot|Myconid
Minicoid|Fungus|Spirillum|Sorcerer|Sage|Druid|Bandit|Rogue
Looter|Murderer|Jababa|Druaga|Elrane|Barbatos|Lloyd|Colette
Thanatos|Dhaos|Dhaos|Elrane|Rutee|Reala|Chester|Farah
Keele|Pony|Klyte|Zelos|Sheena|Shizel|Claus|Philia
Keele|Harold|Raine|Kratos|Genis|Mimic (M)|Mimic (F)|Mimic (M)
Mimic (F)|Valkyrie|Celsius|Bruiser|Chelsea|Garr|Presea|Ras
Chat|Regal|Yggdrasil|Barbatos|Julio|Caro|HRX-2|Cress
Stahn|Reid|Kyle|Lloyd|Lilith|Julio|Caro|Judas
Mint|Yggdrasil|Shizel|Leon
"""
NAMES = [name for line in NAMES.split("\n") if line for name in line.split("|")]


def patch(src):
    if len(NAMES)!=212 or max(map(len,NAMES))>WIDTH:
        raise ValueError("Bad enemy name list")
    if any(src[POOL:POOL_END]):
        raise ValueError("Enemy name bank occupied")
    out, pool, seen, meanings = bytearray(src), bytearray(), {}, {}
    for i,name in enumerate(NAMES):
        ref = BASE+i*SIZE
        old = struct.unpack_from("<I",src,ref)[0]-0x8000000
        if not 0x105000<=old<0x105800:
            raise ValueError(f"Enemy {i}: unexpected name pointer {old:x}")
        # Records that share a Japanese name must share the English one.
        raw = src[old:src.index(0,old)]
        if meanings.setdefault(raw,name)!=name:
            raise ValueError(f"Enemy {i}: {name} is also {meanings[raw]}")
        if name not in seen:
            seen[name] = 0x8000000+POOL+len(pool)
            pool += name.encode()+b"\0"
        struct.pack_into("<I",out,ref,seen[name])
    if len(pool)>POOL_END-POOL:
        raise ValueError("Enemy names overflow")
    out[POOL:POOL+len(pool)] = pool
    if struct.unpack_from("<8H",src,ELEMENTS)!=tuple(range(0x80,0x88)):
        raise ValueError("Unexpected element symbols")
    # Keep codes 80..87. The text renderer maps them through the halfword
    # table at 7c1938 to map cells 1a4..1ab, then to tiles bb..c2.
    tiles = bytearray(unpack(src[TILES:TILES_END], 0x3c00))
    for code, rows in enumerate(ICONS.values(), 0x80):
        cell = struct.unpack_from("<H", src, 0x7c1938 + 2*code)[0]
        tile = src[MAP+cell]
        if cell != code+0x124 or tile != code+0x3b:
            raise ValueError("Unexpected enemy element tile")
        tiles[tile*64:(tile+1)*64] = bytes(
            BATTLE_COLORS[pixel] for row in (*rows, ".......") for pixel in row+".")
    block = pack(tiles)
    if len(block) > TILES_END-TILES or unpack(block,len(tiles)) != tiles:
        raise ValueError(f"Enemy tile compression failed ({len(block)} bytes)")
    out[TILES:TILES_END] = block.ljust(TILES_END-TILES, b"\0")
    # "Weak:" is a cell longer than the original label. Start its list at cell 6.
    if src[WEAK:WEAK+2]!=b"\x05\x20":
        raise ValueError("Unexpected weakness column")
    out[WEAK] = 6
    return bytes(out)
