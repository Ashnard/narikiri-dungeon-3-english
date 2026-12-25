"""Inventory, recipes and formation controls in the mission menu."""
import struct
from opening import pack, unpack
from wardrobe import lettering
import vwf


ITEMS = [
    ("Apple Gel", "Restores 30％ of max HP."),
    ("Orange Gel", "Restores 30％ of max TP."),
    ("Melange Gel", "Restores 30％ of max HP and TP."),
    ("Lemon Gel", "Restores 60％ of max HP."),
    ("Pineapple Gel", "Restores 60％ of max TP."),
    ("Miracle Gel", "Restores 60％ of max HP and TP."),
    ("Elixir", "Fully restores HP and TP."),
    ("Panacea Bottle", "Cures status ailments."),
    ("Life Bottle", "Revives a fallen ally in battle."),
    ("Hourglass", "Briefly freezes enemies in battle."),
    ("Magic Lens", "Reveals an enemy's stats."),
    ("Lockpick Set", "Unlocks doors."),
    ("Talisman", "Raises defense by 10％."),
    ("Paralysis Charm", "Prevents paralysis."),
    ("Stun Charm", "Halves stun duration."),
    ("Blue Talisman", "Raises defense by 15％."),
    ("Poison Charm", "Prevents poison and TP drain."),
    ("Freeze Charm", "Prevents freezing and blocks\ncold damage on the map."),
    ("Elven Boots", "Light green boots that make\nyou run faster in battle."),
    ("Jet Boots", "Boosts movement speed in battle."),
    ("Persian Boots", "Cute paws raise defense by 20％."),
    ("Magic Mist", "Helps you flee battles faster."),
    ("Krona Symbol", "Prevents all status ailments."),
    ("Warrior Symbol", "Raises attack by 10％."),
    ("Mystic Symbol", "Shortens casting time."),
    ("Aqua Cape", "Reduces water damage and blocks\ncold damage on the map."),
    ("Thunder Cape", "Reduces lightning damage."),
    ("Flare Cape", "Reduces fire damage and blocks\nheat damage on the map."),
    ("Cape", "A cloth cape that raises\ndefense slightly."),
    ("Leather Cape", "A rainproof cape that raises\ndefense slightly."),
    ("Emerald Ring", "Cuts TP costs by one third."),
    ("Faerie Ring", "Halves TP costs."),
    ("Protect Ring", "Reduces elemental damage."),
    ("Mental Ring", "Periodically restores 1％ of TP."),
    ("Resist Ring", "Reduces dark damage."),
]
for name in "Bread Pasta Rice Meat Lettuce Cabbage Egg Tomato Onion Potato Milk Cheese Seafood Fruit".split():
    stat = "HP" if name in ("Bread","Pasta","Rice","Meat","Seafood") else "TP"
    ITEMS.append((name, f"Ingredient. Restores 1％ of\neach ally's max {stat}."))

REWARDS = {
    56: ("Deck Brush","A brush for scrubbing decks.\nCostume base for Stahn."),
    66: ("Rasheans Cloth","Traditional Rasheans fabric.\nCostume base for Farah."),
    79: ("World of One","A wooden cup-and-ball toy.\nCostume base for Genis."),
    80: ("Chosen's Robe","The robes of Sylvarant's Chosen.\nCostume base for Colette."),
}

RECIPES = [
    ("Rice Ball","Made with love."),
    ("Sashimi","A nutritious taste of the sea."),
    ("Fruit Punch","A medley of sweet fruit."),
    ("Meat Pot","Simple, hearty and filling."),
    ("Fish Pot","A hot pot to warm you up."),
    ("Salad","A mix of crisp, fresh veggies."),
    ("Napolitan","Pasta in a rich tomato sauce."),
    ("Fruit Sub","A naturally sweet sandwich."),
    ("Juice","A blend of your favorite fruits."),
    ("Burger","Grilled meat on a bun."),
    ("Omelet Rice","A favorite at any age."),
    ("Risotto","Rice simmered in broth."),
    ("Sandwich","Perfect for a packed lunch."),
    ("Paella","Bursting with seafood and flavor."),
    ("Pescatore","A fisherman's seafood pasta."),
    ("Toast","Sweet, fluffy French toast."),
    ("Rolls","Cabbage rolls full of juicy meat."),
    ("Beef Stew","Simmered low and slow."),
    ("Cream Stew","The secret is the white sauce."),
    ("Curry Rice","Just enough spice for a kick."),
    ("Gratin","Cheese and white sauce in harmony."),
    ("Omelet","Farah's signature omelet."),
]

MESSAGES = {
    0xcd8d4: (0x1be708,"%0t%lNo data yet."),
    0xcdc0c: (0x1be724,"Gald %5d"),
    0xcdf38: (0x1be790,"Drops"),
    0xcdf50: (0x1be7a8,"\nMagic resist"),
    0xce0e0: (0x1be828,"Element\n"),
    0xce0e4: (0x1be834,"Resists\n\n\n\n"),
    0xce0e8: (0x1be840,"Weak to"),
    0xc5f88: (0x148998,"EXP   %8d"),
    0x16a38: (0x113d60,"Atk:"),
    0x16a40: (0x113d6c,"Res:"),
    0x16a44: (0x113d74,"Weak:"),
    0xd7550: (0x1c2da0,"%0t%lLeft/Right: Select a character\nUp/Down: Choose a leader"),
    0xd7bfc: (0x1c2da0,"%0t%lLeft/Right: Select a character\nUp/Down: Choose a leader"),
    0xd7d64: (0x1c2dd8,"%0t%lLeft/Right: Move character\nA: Confirm"),
    0xd7e38: (0x1c2e00,"%0t%lLeft/Right: Change leader\nUp/Down: Select a character"),
    0xd8244: (0x1c2e48,"%lIngredients\n"),
    0xd82dc: (0x1c2e74,"%0t%lCook before moving your team\nduring a mission.%k"),
    0xd82f8: (0x1c2eb0,"%0t%lRecipe unknown.%k"),
    0xd8310: (0x1c2ecc,"%0t%lNot enough ingredients.%k"),
    0xd8350: (0x1c2ee4,"%0t%lEach team can cook once per turn.%k"),
    0xd8454: (0x1c2f28,"%0t%lMake %s?"),
    0xd8468: (0x1c2f40,"%0t%lDelicious! Cooking succeeded."),
    0xd84fc: (0x1c2f64,"%0t%lYuck! Cooking failed."),
    0x9ac4: (0x1121ac,"Restore %d%% HP and TP"),
    0x9ad0: (0x1121c0,"Restore %d%% HP"),
    0x9b0c: (0x1121d0,"Restore %d%% TP"),
    0x9b10: (0x1121e0,", cure ailments"),
    0xcd490: (0x1be6a0,"Plan"),
    0xcc0dc: (0x1be62c,"%s"),
    0xca870: (0x1be508,"Remove arte"),
    0xcb238: (0x1be534,"%0t%lNo need to use that here.%k"),
    0xcb200: (0x1be558,"%0t%lEach team can do this\nonce per turn.%k"),
    0xcc80c: (0x1be65c,"%0t%lNot enough TP."),
    0x12b68: (0x1138d8,"%hNoMagic%h"),
    0xb2860: (0x147ec8,"%0tChoose one team\nto guard these stairs."),
    0xb060c: (0x147a60,"Druaga's Tower Top"),
    0xd57ac: (0x1c26cc,"%0t%l%s and %s\nare already on a team."),
    0xf1d304: (0x1be59c,"Remove equipment."),
}
for i in range(9):
    MESSAGES[0xb05c4+i*8] = (0x1479ac+i*20,f"Druaga's Tower {i+1}F")
for i,name in enumerate(("Attack","Defense","Int.","Speed")):
    MESSAGES[0xcdf28+i*4] = (0x1be740+i*20,name.ljust(10)+"%5d\n")
    MESSAGES[0xcdfc0+i*4] = (0x1be7d8+i*20,name.ljust(9)+"?????\n")
for i,(offset,label) in enumerate(zip((0x1be6dc,0x1be6cc,0x1be6c0,0x1be6b4,0x1be6a8),
        ("Fight freely","All out","Defend","Hold back","No artes"))):
    MESSAGES[0xf1d3c8+i*4] = (offset,label)


SHORT = {"Rice Ball":"Onigiri","Fruit Punch":"Punch","Napolitan":"Pasta",
         "Fruit Sub":"FruitSub","Omelet Rice":"Omurice","Pescatore":"Seafood",
         "Beef Stew":"Beef Pot","Cream Stew":"Stew","Curry Rice":"Curry"}


def graphics(src,rom,latin):
    base = 0xf1d8f4
    # Three sprites span the manual arte assignment header.
    for start,end,raw in [(0xf27730,0xf27794,lettering("SET",24,8,15,4)+bytes(32)),
                          (0xf27794,0xf27818,lettering("ARTES",32,8,15,4)),
                          (0xf27818,0xf2786c,bytes(128))]:
        unpack(src[start:end],128)
        encoded = pack(raw)
        if len(encoded)>end-start:
            raise ValueError(hex(start))
        rom[start:start+len(encoded)] = encoded
    flip = pack(lettering("FLIP",32,8,15,4))
    if len(flip)>0x84:
        raise ValueError("Formation control hint too large")
    rom[0xf28ccc:0xf28d50] = flip.ljust(0x84,b"\0")
    def tile(i):
        return src[base+i*32:base+i*32+32]
    for first,n,label in [(0xd9,7,"Newest"),(0x100,4,"All"),(0x104,4,"Items"),
                          (0x108,6,"Food"),(0x10e,8,"Roots"),(0x116,4,"Equip"),
                          (0x95,4,"Off"),(0x282,10,"Formation")]:
        bg = bytearray()
        for row in range(2):
            for col in range(n):
                if first==0x282:
                    bg.extend(tile(0x2ad))
                else:
                    edge = -1 if n>=7 and col==0 else int(n==8 and col==7)
                    bg.extend(tile(0x28d+3*row+edge))
        tiles = lettering(label,8*n,16,13,14,latin if n>4 else None,bg)
        for row in range(2):
            start = base+32*(first+row*32)
            rom[start:start+32*n] = tiles[row*32*n:(row+1)*32*n]

    # The leader tag is split across two objects, 32 and 8 pixels wide.
    ink = lettering("Leader",40,16,15,12)
    for begin,end,width,left in [(0xf27ce4,0xf27da8,32,0),(0xf27da8,0xf27ddc,8,32)]:
        data = bytearray(unpack(src[begin:end],width*8))
        for y in range(1,11):
            for x in range(width):
                xx = x+left
                if xx in (0,39):
                    continue
                yy = y+2
                pos = (yy//8*5+xx//8)*32+yy%8*4+xx%8//2
                shift = x%2*4
                color = ((ink[pos]>>shift)&15) or 14
                pos = (y//8*(width//8)+x//8)*32+y%8*4+x%8//2
                data[pos] = (data[pos]&~(15<<shift)) | color<<shift
        packed = pack(data)
        if len(packed)>end-begin:
            raise ValueError((hex(begin),len(packed)))
        rom[begin:begin+len(packed)] = packed


def patch(src, latin):
    rom = bytearray(src)
    graphics(src,rom,latin)
    pos = 0xfd2000
    def put(site,text):
        nonlocal pos
        raw = text.encode("cp932")+b"\0"
        if pos+len(raw)>0xfd5000 or any(src[pos:pos+len(raw)]):
            raise ValueError("Mission menu bank occupied")
        struct.pack_into("<I",rom,site,0x8000000+pos)
        rom[pos:pos+len(raw)] = raw
        pos = (pos+len(raw)+3)&~3

    for site,(old,text) in MESSAGES.items():
        if struct.unpack_from("<I",src,site)[0]!=0x8000000+old:
            raise ValueError(hex(site))
        put(site,text)
    for base,stride,rows,low,high in [
            (0x105770,24,ITEMS,0x107000,0x107e00),
            (0x74c67c,20,RECIPES,0x111cec,0x1121a0)]:
        for i,(name,desc) in enumerate(rows):
            if any(vwf.measure(line,latin)>216 for line in desc.splitlines()):
                raise ValueError(desc)
            labels = (name,desc) if stride==24 else (name,SHORT.get(name,name),desc)
            if stride==20 and len(labels[1])>8:
                raise ValueError(name)
            for j,text in enumerate(labels):
                ref = base+i*stride+j*4
                old = struct.unpack_from("<I",src,ref)[0]-0x8000000
                if not low<=old<=high:
                    raise ValueError((hex(ref),hex(old)))
                put(ref,text)
    for i,record in REWARDS.items():
        for j,text in enumerate(record):
            ref = 0x105758+i*24+j*4
            old = struct.unpack_from("<I",src,ref)[0]-0x8000000
            if not 0x106000<=old<=0x107600:
                raise ValueError(hex(old))
            put(ref,text)
    return bytes(rom)
