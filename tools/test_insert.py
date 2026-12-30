import unicodedata
import unittest
import re
import struct
import speakers
import opening
import scenes
import json
import battle
import hints
import joins
import library
import logo
import map_labels
import commands
import enemies
import wardrobe
import settings
import mission_menu
import mission_names
import menu_labels
import shop_items
import town_menu
import title
import check
from check import insert, latin_keyboard, ROOT, vwf, relocate, check_layout
from extract import candidates


class CostumeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = (ROOT/"rom/narikiri3.gba").read_bytes()
        cls.font = vwf.font(cls.src)
        cls.out = wardrobe.patch(cls.src,cls.font)

    def string_at(self,ref):
        pos = struct.unpack_from("<I",self.out,ref)[0]-0x08000000
        self.assertTrue(0xfd0000 <= pos < 0xfd1000)
        return self.out[pos:self.out.index(0,pos)].decode("cp932")

    def test_prompts_and_stats(self):
        for old,refs,label in wardrobe.PROMPTS:
            original = self.src[old:self.src.index(0,old)]
            for ref in refs:
                self.assertEqual(self.string_at(ref),label)
            for control in ("%0t","%l","%k","%s","%4d"):
                self.assertEqual(original.count(control.encode()),label.count(control))
            if "%4d" in label:
                self.assertEqual(len((label % 1234).strip()),13)
            else:
                sample = label.replace("%0t","").replace("%l","").replace("%k","")
                for line in sample.replace("%s","WWWWWW").splitlines():
                    self.assertLessEqual(vwf.measure(line,self.font),208)

    def test_costume_records(self):
        self.assertEqual(len(wardrobe.CLASSES),36)
        for i,name in enumerate(wardrobe.CLASSES):
            for ref in (0x7bfb40+8*i,0x100d44+72*i,0x100d48+72*i):
                self.assertEqual(self.string_at(ref),name)
                self.assertLessEqual(len(name),8)
        for i,(name,desc) in wardrobe.SKILLS.items():
            base = 0x7431f0+i*20
            self.assertEqual([self.string_at(base+j) for j in (0,4,8)],[name,name,desc])
            self.assertLessEqual(len(name),13)
            self.assertLessEqual(vwf.measure(desc,self.font),208)

    def test_confirmation_sprites(self):
        self.assertEqual(len(self.src),len(self.out))
        for a,b,c,label in [(0xf297b8,0xf298bc,0xf299a8,"Yes"),
                            (0xf299a8,0xf29aac,0xf29ba8,"No")]:
            self.assertEqual(self.out[a:b],self.src[a:b])
            self.assertEqual(opening.unpack(self.out[b:c],256),
                             wardrobe.lettering(label,32,16,15,8,self.font))


class MissionTests(unittest.TestCase):
    def test_mission_menu_records(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        out = mission_menu.patch(src,vwf.font(src))
        self.assertEqual(len(src),len(out))
        def label(ref):
            p = struct.unpack_from("<I",out,ref)[0]-0x8000000
            self.assertTrue(0xfd2000<=p<0xfd5000)
            return out[p:out.index(0,p)].decode("cp932")
        self.assertEqual(len(mission_menu.ITEMS),49)
        for i,(name,desc) in enumerate(mission_menu.ITEMS):
            p = 0x105770+i*24
            self.assertEqual((label(p),label(p+4)),(name,desc))
            self.assertEqual(out[p+8:p+24],src[p+8:p+24])
        self.assertEqual(len(mission_menu.RECIPES),22)
        for i,(name,desc) in enumerate(mission_menu.RECIPES):
            p = 0x74c67c+i*20
            self.assertEqual((label(p),label(p+8)),(name,desc))
            self.assertLessEqual(len(label(p+4)),8)
            self.assertEqual(out[p+12:p+20],src[p+12:p+20])
        for ref,(_,text) in mission_menu.MESSAGES.items():
            self.assertEqual(label(ref),text)

    def test_settings_windows(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        out = settings.patch(src,vwf.font(src))
        self.assertEqual(len(src),len(out))
        def label(site):
            pos = struct.unpack_from("<I",out,site)[0]-0x8000000
            self.assertTrue(0xfd1000 <= pos < 0xfd2000)
            return out[pos:out.index(0,pos)].decode("ascii")
        for row,site in enumerate((0xd02b6,0xd02ca,0xd02de)):
            choices = [label(0xf1d494+row*12+j*4) for j in range(3)]
            self.assertEqual("".join(choices).split(),[c.strip() for c in choices])
            self.assertLessEqual(sum(map(len,choices)),out[site+4])
            self.assertLessEqual(out[site]+out[site+4],29)
        for i,text in enumerate(settings.HELP):
            self.assertEqual(label(0xf1d4b8+i*4),"%0t%l"+text)
        self.assertEqual(len(label(0xd083c).splitlines()),6)
        self.assertEqual(label(0xda324),"%16g:Scroll %1g:Back %17g%18g:Team")

    def test_command_graphics(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        font = vwf.font(src)
        result = commands.patch(src,font)
        self.assertEqual(len(result),len(src))
        self.assertEqual(result[0xe72ec0:0xe72ee0],src[0xe72ec0:0xe72ee0])
        self.assertEqual(result[0xe74858:0xe74a60],src[0xe74858:0xe74a60])
        for turn in commands.TURNS:
            a,b,size = turn[:3]
            self.assertEqual(opening.unpack(result[a:b],size),commands.turn_label(src,font,turn))
        self.assertTrue(result[0xe74e48:]==src[0xe74e48:])
        for a,b,label in commands.RESULTS:
            original = opening.unpack(src[a:b],2176)
            updated = opening.unpack(result[a:b],2176)
            self.assertEqual(updated,commands.result_banner(original,label,font))
            for tile in (*range(24,32),*range(56,64),67):
                self.assertEqual(updated[tile*32:tile*32+32],original[tile*32:tile*32+32])
        for a,b,label,width in commands.BANNERS:
            self.assertEqual(opening.unpack(result[a:b],width*16),
                             commands.banner(label,width,font))
        template = list(commands.buttons(src))[8]
        images = list(commands.buttons(result))
        self.assertEqual(len(images),15)
        for i,label in enumerate(commands.LABELS):
            self.assertEqual(sorted(commands.order(i)),list(range(16)))
            self.assertEqual(images[i],commands.draw(template,label,font))
        for addr in (0x14738c,0x147420):
            self.assertTrue(result.startswith(b"%0g:OK/%1g:Cancel\0",addr))

    def test_mission_references(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        translations = json.loads((ROOT/"english.json").read_text("utf8"))
        refs, rows = {}, []
        for pos, sites, jp in candidates(src):
            event = [s for s in sites if 0x148e88<=s<=0x149e2c or 0x16e740<=s<=0x16eccc]
            if event:
                refs[pos] = event
                rows.append((pos,jp.encode("cp932"),translations[f"{pos:06x}"].encode()))
        self.assertIn(0x16e9a8,refs)
        self.assertIn(0x16ea80,refs)
        self.assertEqual(len(rows),64)
        result = relocate(src,refs,rows)
        for pos,_,en in rows:
            for site in refs[pos]:
                dest = struct.unpack_from("<I",result,site)[0]-0x08000000
                self.assertEqual(result[dest:result.index(0,dest)],en)


class MapTests(unittest.TestCase):
    def test_all_location_pairs(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        out = map_labels.patch(src)
        self.assertEqual(len(src), len(out))
        self.assertTrue(out[:0x75f560] == src[:0x75f560])
        self.assertTrue(out[0x75f5d8:0x7ac6bc] == src[0x75f5d8:0x7ac6bc])
        self.assertTrue(out[0x7add88:] == src[0x7add88:])
        labels = json.loads((ROOT/"map_labels.json").read_text("utf8"))
        offsets = [0x75f474+p for p in struct.unpack_from("<31I",out,0x75f560)]
        self.assertEqual(offsets[-1],0x7add88)
        for i, key in enumerate(map_labels.KEYS):
            pair = struct.unpack_from("<II",src,0x146b68+8*i)
            self.assertEqual(pair,(58+i,73+i))
            for entry, expected in zip(pair,map_labels.render(labels[key])):
                a,b = offsets[entry-58:entry-56]
                self.assertEqual(a%4,0)
                self.assertEqual(opening.unpack(out[a:b],256),expected)
        with self.assertRaises(ValueError):
            map_labels.render("W"*16)


class OpeningTests(unittest.TestCase):
    def test_cards_roundtrip_and_boundaries(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        font = vwf.font(src)
        result = opening.patch(src, font)
        self.assertTrue(result[:0x74d160] == src[:0x74d160])
        self.assertTrue(result[0x7509e0:] == src[0x7509e0:])
        cards = json.loads((ROOT/"opening.json").read_text("utf8"))
        offsets = struct.unpack_from("<5I", src, opening.TABLE+4)
        for lines,a,b in zip(cards,offsets,offsets[1:]):
            region = slice(opening.TABLE+a,opening.TABLE+b)
            original = opening.unpack(src[region])
            self.assertEqual(opening.unpack(opening.pack(original)), original)
            self.assertEqual(opening.unpack(result[region]), opening.render(lines,font))
        with self.assertRaises(ValueError):
            opening.render(["W"*30,"a","b"],font)


class TitleTests(unittest.TestCase):
    def test_choices_and_boundaries(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        font = vwf.font(src)
        result = title.patch(src, font)
        offsets = struct.unpack_from("<9I", src, title.BASE+4)
        # Entries 4 to 6 are the menu choices. The logo, Press Start and
        # credits around them stay as they were.
        start, end = title.BASE+offsets[4], title.BASE+offsets[7]
        self.assertTrue(result[:start] == src[:start])
        self.assertTrue(result[end:] == src[end:])
        for entry, widths, left, label in title.LABELS:
            data = title.render(label, widths, left, font)
            self.assertEqual(opening.unpack(result[title.BASE+offsets[entry]:end], len(data)), data)
        with self.assertRaises(ValueError):
            title.render("Suspended Game", (64,), 1, font)


class TownMenuTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = (ROOT / "rom/narikiri3.gba").read_bytes()
        cls.font = vwf.font(cls.src)

    def test_labels_keep_other_cells(self):
        result = menu_labels.patch(self.src, self.font)
        drawn = {cell+32*row for table,rows in ((menu_labels.TABS,2),(menu_labels.ROWS,2),(menu_labels.TALL,3))
                 for _,cells in table for cell in cells for row in range(rows)}
        drawn |= {cell for _,grid,_ in menu_labels.SIGNS for row in grid for cell in row}
        drawn |= {0x2af,0x2b0,0x2b1}
        base = menu_labels.SHEET
        for cell in range(0x380):
            same = result[base+cell*32:base+cell*32+32] == self.src[base+cell*32:base+cell*32+32]
            if cell not in drawn:
                self.assertTrue(same, hex(cell))
        # Every window uses this border tile, which also ends one shop sign.
        self.assertEqual(result[base+0x291*32:base+0x292*32], self.src[base+0x291*32:base+0x292*32])

    def test_conditions_fit_their_sprites(self):
        script = json.loads((ROOT/"english.json").read_text("utf8"))
        rows = {k:v for k,v in script.items() if 0x1121f8<=int(k,16)<=0x1126bc}
        table = struct.unpack_from("<317I",self.src,0x74c98c)
        used = {f"{p-0x8000000:x}" for p in table if 0x81121f8<=p<=0x81126bc}
        self.assertEqual(set(rows), used-{"11255c"})  # a lone dash
        for key,text in rows.items():
            # Names have their own width. The last letter ends in a blank column.
            if "@" not in text:
                self.assertLessEqual(vwf.measure(text,self.font)-1, vwf.slice_width(text), key)

    def test_list_titles_reserve_their_full_width(self):
        latin = vwf.font(self.src)
        for key,en in json.loads((ROOT/"english.json").read_text("utf8")).items():
            if check.TITLES[0] <= int(key,16) <= check.TITLES[1]:
                text = check.title_text(key,en,latin)
                self.assertLessEqual(vwf.measure(en,latin), 6*len(text))

    def test_enemy_names(self):
        """Every battle name is short ASCII, and nothing else in a record moves."""
        out = enemies.patch(self.src)
        for i,name in enumerate(enemies.NAMES):
            ref = enemies.BASE+i*enemies.SIZE
            pos = struct.unpack_from("<I",out,ref)[0]-0x8000000
            self.assertEqual(out[pos:out.index(0,pos)].decode("ascii"), name)
            self.assertLessEqual(len(name), 9)
            self.assertEqual(out[ref+4:ref+enemies.SIZE], self.src[ref+4:ref+enemies.SIZE])
        self.assertEqual(struct.unpack_from("<8H",out,enemies.ELEMENTS), tuple(range(128,136)))
        old,new = (opening.unpack(data[enemies.TILES:enemies.TILES_END],0x3c00)
                   for data in (self.src,out))
        self.assertEqual(old[:187*64]+old[195*64:], new[:187*64]+new[195*64:])
        self.assertEqual(len(set(enemies.ICONS.values())), 8)
        for tile,rows in enumerate(enemies.ICONS.values(),187):
            self.assertEqual(len(rows),7)
            for y,row in enumerate(rows):
                self.assertEqual(len(row),7)
                start = tile*64+y*8
                self.assertEqual(new[start:start+7],bytes(map(enemies.BATTLE_COLORS.__getitem__,row)))
            self.assertEqual(new[tile*64+56:tile*64+64],b"\xa1"*8)

    def test_mission_end_messages(self):
        """Result messages with the longest place name, and the failure scenes."""
        script = json.loads((ROOT/"english.json").read_text("utf8"))
        place = max(town_menu.PLACES.values(), key=lambda name: vwf.measure(name,self.font))
        for key in ("1488fc","148978"):
            text = script[key].replace("%s",place).replace("%d","99")
            first, last = (vwf.measure(line,self.font) for line in text.split("\n"))
            self.assertLessEqual(first, 216)
            self.assertLessEqual(last, 204)  # leaves room for the arrow
        for pos in range(0x1ba718,0x1ba94c,4):
            target = struct.unpack_from("<I",self.src,pos)[0]-0x8000000
            if 0x1ba97c <= target <= 0x1baa68:
                self.assertIn(f"{target:x}", script)

    def test_mission_names(self):
        m = mission_names
        result = m.patch(self.src)
        table = slice(m.BASE+4,m.BASE+4+100)
        offsets = struct.unpack_from("<25I",result,m.BASE+4)
        for name,offset in zip(m.NAMES,offsets):
            self.assertEqual(opening.unpack(result[m.BASE+offset:m.END],512), m.render(name))
        changed = [i for i in range(m.BASE,m.END+64) if result[i]!=self.src[i]]
        self.assertTrue(all(table.start<=i<table.stop or m.START<=i<m.END for i in changed))
        self.assertEqual(result[:m.BASE]+result[m.END:], self.src[:m.BASE]+self.src[m.END:])

    def test_moved_sprites_resolve(self):
        result = menu_labels.patch(self.src, self.font)
        archive = menu_labels.ARCHIVE
        old = struct.unpack_from("<111I", self.src, archive+4)
        new = struct.unpack_from("<111I", result, archive+4)
        for text,blocks,ink,edge,align in menu_labels.STRIPS:
            width = sum(block[2] for block in blocks)
            expected = menu_labels.lettering(text,width,8,ink,edge,align=align)
            data = b""
            for start,_,w in blocks:
                p = archive+new[old.index(start-archive)]
                data += opening.unpack(result[p:p+300], w*4)
            self.assertEqual(data, bytes(expected))

    def test_text_controls_and_formatter(self):
        # The game formatter drops a percent sign and the next letter unless
        # it is one of these conversions.
        allowed = re.compile(r"%\d*[cdghklrstxG%]")
        texts = [text for _,text,_ in town_menu.entries(self.src)]
        texts += [desc for _,desc in mission_menu.ITEMS] + [d for _,d,_ in shop_items.ROOTS.values()]
        texts += [desc for _,desc in wardrobe.SKILLS.values()]
        for text in texts:
            self.assertNotIn("%", allowed.sub("",text), text)
        for offset,text,_ in town_menu.entries(self.src):
            jp = self.src[offset:self.src.index(0,offset)].decode("cp932")
            self.assertEqual(town_menu.controls(jp), town_menu.controls(text))

    def test_shop_table(self):
        rom = (ROOT / "build/narikiri3-en.gba").read_bytes()
        code = shop_items.CODE
        self.assertEqual(rom[code:code+16], self.src[shop_items.RECORD:shop_items.RECORD+16])
        table = struct.unpack_from("<I",rom,code+16)[0]-0x8000000
        for i in range(1,shop_items.COUNT):
            a, b = table+i*24, shop_items.TABLE+i*24
            # Price, flags and description match the main table.
            self.assertEqual(rom[a+4:a+24], rom[b+4:b+24])
            start = struct.unpack_from("<I",rom,a)[0]-0x8000000
            self.assertLessEqual(rom.index(0,start)-start, shop_items.CELLS)


class SpeakerTests(unittest.TestCase):
    def test_labels_and_aliases(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        result = speakers.patch(src)

        def label(pos):
            addr = struct.unpack_from("<I", result, pos)[0] - 0x08000000
            return result[addr:result.index(0, addr)].decode("ascii")

        for i in range(speakers.COUNT):
            pos = speakers.FIRST + 20*i
            name = label(pos+4)
            if len(name) <= 5 and name.isalpha():  # name entry refuses these
                addr = struct.unpack_from("<I", result, pos)[0] - 0x08000000
                wide = result[addr:result.index(0, addr)].decode("cp932")
                self.assertEqual(unicodedata.normalize("NFKC", wide), name)
                self.assertEqual(len(wide.encode("cp932")), 2*len(name))
            else:
                self.assertEqual(src[pos:pos+4], result[pos:pos+4])
            self.assertEqual(src[pos+16:pos+20], result[pos+16:pos+20])
            self.assertTrue(0 < len(label(pos+4)) <= result[0xc760e])
            if i != 93:  # last alias is player RAM
                self.assertTrue(0 < len(label(pos+12)) <= result[0xc760e])
        self.assertEqual(label(0xec7ce0), "Dr. Brown")
        self.assertEqual(label(0xec7ce8), "???")
        for offset in (0x741dc4, 0x741dd0):
            self.assertEqual(label(offset), "Julio")
            self.assertEqual(label(offset+4), "Caro")
        self.assertEqual(label(0xc7c68), "Evil ")
        for site in speakers.SYSTEM_NAMES:
            high, low = struct.unpack_from("<HH", result, site)
            offset = (high & 0x7ff) << 12 | (low & 0x7ff) << 1
            offset -= (offset & 0x400000) << 1
            self.assertEqual(site+4+offset, speakers.COMPACT_NAME)


class KeyboardTests(unittest.TestCase):
    def test_only_page_initialization_changes(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        result = latin_keyboard(src)
        self.assertEqual(result[0xd6022:0xd6026], bytes.fromhex("02203075"))
        self.assertTrue(result[:0xd6022] == src[:0xd6022])
        self.assertTrue(result[0xd6026:] == src[0xd6026:])
        with self.assertRaises(ValueError):
            latin_keyboard(result)


class DialogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.font = vwf.font((ROOT / "rom/narikiri3.gba").read_bytes())

    def test_proportional(self):
        self.assertLess(vwf.measure("iii", self.font), vwf.measure("WWW", self.font))
        self.assertEqual(vwf.measure(" @D", self.font), 76)
        self.assertLessEqual(vwf.measure("Can we really go meet our heroes?", self.font), 204)

    def test_minimap_hint_fits_its_box(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        out = settings.patch(src,vwf.font(src))
        for text,width in ((0xda324,0xda30e),(0xda358,0xda334)):
            pos = struct.unpack_from("<I",out,text)[0]-0x8000000
            line = out[pos:out.index(0,pos)].decode("ascii")
            self.assertLessEqual(len(re.sub(r"%\d+g","@",line)), out[width])

    def test_hero_names_fit_their_boxes(self):
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        out = settings.patch(src,vwf.font(src))
        longest = max(len(hero[0]) for hero in town_menu.HEROES)
        for width in (0xda1f2,0xcb6d0,0xcbbf4,0xca290,0xa8d12):
            self.assertEqual(out[width+1], 0x23)
            self.assertGreaterEqual(out[width], longest)
        for site,text in ((0xdd24cc,b"Enemies\0"),(0xafa88,b"Katz\0")):
            pos = struct.unpack_from("<I",out,site)[0]-0x8000000
            self.assertEqual(out[pos:pos+len(text)], text)
            self.assertLess(len(text), out[0xa8d12]+2)

    def test_joined_lines(self):
        """Names and numbers are printed in one call. Other pieces end in 12 blank pixels."""
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        out = joins.patch(src)
        self.assertEqual(out[joins.COUNT:joins.COUNT+8], "%s×%d".encode("cp932").ljust(8,b"\0"))
        self.assertEqual(out[joins.COST:joins.COST+8], b"%s (%d)\0")
        self.assertEqual(joins.call(0xcc764,0x6614), src[0xcc764:0xcc768])
        for site,code in joins.CODE.items():
            self.assertEqual(len(code), len(bytes.fromhex(joins.EXPECTED[site])))
        with self.assertRaises(ValueError):
            joins.patch(out)
        for site,(_,text) in settings.PARTY.items():
            if 0xf1d2e0 <= site < 0xf1d300 or site == 0xca5c4:
                self.assertTrue(text.endswith("   "))

    def test_entered_names_have_narrow_letters(self):
        """Every keyboard symbol has a full-width twin in the renderer's table."""
        src = (ROOT / "rom/narikiri3.gba").read_bytes()
        table = [src[0xffe80+2*i:0xffe82+2*i] for i in range(95)]
        self.assertEqual(len(set(table)), 95)
        for code in range(33,127):
            if chr(code).isalnum() or chr(code) in "!?#&:+*/=":
                wide = chr(code+0xfee0).encode("cp932")
                self.assertEqual(table.index(wide), code-32)
        self.assertLessEqual(6*max(self.font[:95]), 72)
        # The search starts at 1, after the space that centers battle messages.
        code = vwf.patch(src, self.font)[vwf.BASE:vwf.BASE+0x400]
        lookup = bytes.fromhex("0120")+bytes.fromhex("46009e5b8e42")
        self.assertEqual(code.count(lookup), 1)

    def test_rows_fit(self):
        self.assertEqual(len(self.font), 96 + 95*32)
        for n, width in enumerate(self.font[:95]):
            self.assertTrue(1 <= width <= 12)
            for y in range(16):
                p = 96 + n*32 + 2*y
                self.assertLess(int.from_bytes(self.font[p:p+2], "little"), 1 << width)


    def test_page_layout(self):
        check_layout("ok", "One\nTwo%k\nThree\nFour", self.font)
        for text in ("One\nTwo\nThree", "One\nTwo%k\nThree\nFour\nFive", "W"*30):
            with self.subTest(text=text), self.assertRaises(ValueError):
                check_layout("bad", text, self.font)


class BattleQuoteTests(unittest.TestCase):
    def test_every_character_quote_is_translated(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        script = json.loads((ROOT/"english.json").read_text("utf8"))
        for table in (0xdd5438, 0xdd5870):
            for i in range(45):
                pos = struct.unpack_from("<I",src,table+8*i+4)[0]-0x8000000
                if pos != 0x1481bc:  # placeholder for characters without a quote
                    self.assertIn(f"{pos:06x}", script)


class SceneTests(unittest.TestCase):
    def test_rejects_a_bare_percent_sign(self):
        latin = vwf.font((ROOT/"rom/narikiri3.gba").read_bytes())
        for text in ("A 97.3% chance", "100%, really", "120%!"):
            with self.assertRaises(ValueError):
                check_layout("0", text, latin)
        check_layout("0", "One%kTwo %2d", latin)

    def test_knows_both_dialogue_commands(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        chosen, other = scenes.find(src, {0x1589ec, 0x158de8})
        self.assertEqual((chosen, other), ([(211,-1),(213,-1)], set()))

    def test_finds_numbered_sections(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        # A mission scene, a night, a briefing, and text that is not dialogue.
        chosen, other = scenes.find(src, {0x14fe9c,0x1aa404,0x1afa08,0x1bda10})
        self.assertEqual(chosen, [(79,-1),(901,5),(904,5)])
        self.assertEqual(other, {0x1bda10})

    def test_sound_data_is_not_a_reference(self):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        built = (ROOT/"build/narikiri3-en.gba").read_bytes()
        dialogue = scenes.pointers(src)
        for pos in check.CHANCE:
            self.assertNotIn(pos, dialogue)
            self.assertEqual(src[pos-64:pos+64], built[pos-64:pos+64])

    def test_viewer_changes_only_its_own_space(self):
        rom = (ROOT/"rom/narikiri3.gba").read_bytes()
        out = scenes.viewer(rom, [(79,-1),(901,5)])
        self.assertEqual(struct.unpack_from("<5i",out,scenes.LIST), (79,-1,901,5,-1))
        ranges = ((scenes.CALL,4),(scenes.STUB,28),(scenes.LIST,20),
                  (scenes.SCRIPT,16),(scenes.TABLE+4*scenes.LIT,4))
        restored = bytearray(out)
        for pos,size in ranges:
            restored[pos:pos+size] = rom[pos:pos+size]
        self.assertEqual(bytes(restored), rom)
        with self.assertRaises(ValueError):
            scenes.viewer(out, [(79,-1)])

    def test_fades_in_after_a_dark_ending(self):
        rom = (ROOT/"rom/narikiri3.gba").read_bytes()
        self.assertTrue(scenes.ends_dark(rom, 524))
        self.assertFalse(scenes.ends_dark(rom, 540))
        out = scenes.viewer(rom, [(524,-1),(540,-1)])
        self.assertEqual(struct.unpack_from("<7i",out,scenes.LIST), (524,-1,scenes.LIT,-1,540,-1,-1))


class BattleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = (ROOT/"rom/narikiri3.gba").read_bytes()
        cls.rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
        cls.font = vwf.font(cls.src)

    def text(self, pos):
        start = struct.unpack_from("<I",self.rom,pos)[0]-0x8000000
        return self.rom[start:self.rom.index(0,start)].decode("cp932")

    def test_every_attack_is_english_and_fits(self):
        allowed = re.compile(r"[ -~％]+")
        for i in range(battle.FIRST,battle.COUNT):
            at = battle.TABLE+i*battle.SIZE
            menu,name,text = (self.text(at+4*k) for k in range(3))
            with self.subTest(attack=i):
                for value in (menu,name,text):
                    self.assertRegex(value, allowed)
                    self.assertIsNone(re.search("[^ -~％]",value))
                self.assertLessEqual(len(menu), battle.MENU)
                self.assertLessEqual(vwf.measure(name,self.font), battle.NAME)
                self.assertLessEqual(vwf.measure(text,self.font), battle.LINE)
            # The data after the three pointers is unchanged.
            self.assertEqual(self.rom[at+12:at+20], self.src[at+12:at+20])

    def test_messages_and_fighter_names(self):
        for pos,english in battle.MESSAGES:
            for ref in battle.references(self.src,pos):
                self.assertEqual(self.text(ref), english)
        for i in (*battle.HEROES,*battle.OTHERS):
            for ref in (battle.FIGHTERS+i*72,battle.FIGHTERS+i*72+4):
                self.assertTrue(self.text(ref).isascii())
        for i in battle.OTHERS:
            self.assertLessEqual(len(self.text(battle.FIGHTERS+i*72+4)), 9)

    def test_message_code_and_ring_labels(self):
        code = (ROOT/"build/battle.bin").read_bytes()
        self.assertEqual(self.rom[battle.CODE:battle.CODE+len(code)], code)
        self.assertEqual(struct.unpack_from("<I",self.rom,battle.HOOK+4)[0], 0x8000001+battle.CODE)
        self.assertEqual(self.rom[battle.BREAK:battle.BREAK+2], b"\xc0\x46")
        self.assertEqual(sum(n for _,n in battle.LABELS), 12)
        used = []
        for i,(label,n) in enumerate(battle.LABELS):
            at = struct.unpack_from("<I",self.src,battle.RING+4*i)[0]-0x8000000
            frames = [self.rom[at+4*k] for k in range(8)]
            used += [f for f in frames if f>5]
            self.assertEqual(frames.count(5), n)
        self.assertEqual(used, list(range(6,18)))


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = (ROOT/"rom/narikiri3.gba").read_bytes()
        cls.rom = (ROOT/"build/narikiri3-en.gba").read_bytes()
        cls.font = vwf.font(cls.src)

    def text(self, pos):
        start = struct.unpack_from("<I",self.rom,pos)[0]-0x8000000
        return self.rom[start:self.rom.index(0,start)].decode("cp932")

    def test_every_monster_is_described(self):
        entries = dict(library.monsters())
        for i in range(library.COUNT):
            at = library.BOOK+i*8
            lines = self.text(at+4).split("\n")
            with self.subTest(monster=i):
                self.assertEqual(lines, entries[i])
                self.assertLessEqual(len(lines), 2)
                for line in lines:
                    self.assertRegex(line, r"^[ -~]+$")
                    self.assertLessEqual(vwf.measure(line,self.font), library.LINE)
            # The picture's position is unchanged.
            self.assertEqual(self.rom[at:at+4], self.src[at:at+4])

    def test_element_discs(self):
        archive = menu_labels.ARCHIVE
        before,after = (struct.unpack_from(f"<{menu_labels.ENTRIES}I",rom,archive+4) for rom in (self.src,self.rom))
        tiles = opening.unpack(self.rom[enemies.TILES:enemies.TILES_END],0x3c00)
        order = ("Origin","Dark","Light","Thunder","Earth","Aqua","Wind","Fire")
        self.assertCountEqual(order, [entry[0] for entry in menu_labels.DISCS])
        self.assertCountEqual(order, menu_labels.BOOK_ICONS)
        self.assertEqual(len(set(menu_labels.BOOK_ICONS.values())), 8)
        for element,start,end,light,mid,shadow in menu_labels.DISCS:
            pos = archive+after[before.index(start-archive)]
            old,new = (menu_labels.unpack(rom[at:at+1024],512) for rom,at in ((self.src,start),(self.rom,pos)))
            with self.subTest(element=element):
                base = (187+order.index(element))*64
                for y in range(8):
                    self.assertEqual(tiles[base+8*y+7],0xa1)
                art = menu_labels.BOOK_ICONS[element]
                self.assertEqual(len(art),16)
                palette = {".":light, "+":mid, "#":shadow}
                for y,row in enumerate(art,4):
                    self.assertEqual(len(row),16)
                    for x,symbol in enumerate(row,4):
                        index = (y//8*4+x//8)*32+y%8*4+x%8//2
                        pixel = new[index] >> (4*(x%2)) & 15
                        self.assertEqual(pixel, palette[symbol])
                self.assertNotEqual(old, new)
                # The shape is the same, so the sprite covers the same pixels.
                self.assertEqual([(b&15>0,b>>4>0) for b in old], [(b&15>0,b>>4>0) for b in new])

    def test_titles_bonuses_and_prompts(self):
        for table,names in ((library.TITLES,library.TITLE_NAMES),(library.BONUSES,library.BONUS_NAMES)):
            for i,name in enumerate(names):
                self.assertEqual(self.text(table+i*4), name)
                self.assertRegex(name, r"^[ -~]{1,9}$")
        for site,_,english in library.OTHERS:
            self.assertEqual(self.text(site), english)


class LogoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src = (ROOT/"rom/narikiri3.gba").read_bytes()
        cls.font = vwf.font(cls.src)
        cls.menu = title.patch(cls.src,cls.font)
        cls.out = logo.patch(cls.menu,cls.font)
        cls.offsets = struct.unpack_from("<9I",cls.out,logo.BASE+4)

    def test_entries_unpack_to_the_drawing(self):
        for entry,data in logo.draw(self.src,self.font).items():
            start = logo.BASE+self.offsets[entry]
            self.assertEqual(opening.unpack(self.out[start:],len(data)),data)

    def test_other_entries_are_untouched(self):
        old = struct.unpack_from("<9I",self.src,logo.BASE+4)
        self.assertEqual(self.offsets[:7]+self.offsets[8:],old[:7]+old[8:])
        for entry,widths,left,label in title.LABELS:
            data = title.render(label,widths,left,self.font)
            self.assertEqual(opening.unpack(self.out[logo.BASE+old[entry]:],len(data)),data)
        for a,b in ((0,logo.BASE+4),(logo.BASE+old[0],logo.BASE+old[1]),
                    (logo.BASE+old[2],logo.BASE+old[6]),(logo.BASE+old[8],len(self.src))):
            self.assertEqual(self.out[a:b],self.menu[a:b])

    def test_creature_and_year_line_are_kept(self):
        def grids(rom,offsets):
            a = opening.unpack(rom[logo.BASE+offsets[1]:],0x3000)
            b = opening.unpack(rom[logo.BASE+offsets[7]:],0xe00)
            return logo.read(a,logo.SCENE),logo.read(b,logo.CREDIT,32)
        old = grids(self.src,struct.unpack_from("<9I",self.src,logo.BASE+4))
        new = grids(self.out,self.offsets)
        for y in range(64):
            for x in range(28):
                self.assertEqual(new[0].get((x,y)),old[0].get((x,y)))
        for y in range(19,32):
            for x in range(224):
                self.assertEqual(new[1].get((x,y)),old[1].get((x,y)))


class HintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        src = (ROOT/"rom/narikiri3.gba").read_bytes()
        cls.font = vwf.font(src)
        # The hint code sits where the battle patch clears the old text.
        cls.src = bytearray(src)
        cls.src[hints.CODE:hints.CODE_END] = bytes(hints.CODE_END-hints.CODE)
        cls.out = hints.patch(bytes(cls.src),cls.font)

    def test_table_and_wording(self):
        for mission in range(hints.COUNT):
            for column in (0,1):
                p = struct.unpack_from("<I",self.out,hints.TABLE+8*mission+4*column)[0]
                line = hints.text(mission,column)
                if line is None:
                    self.assertEqual(p,0)
                    continue
                p -= 0x8000000
                self.assertEqual(self.out[p:self.out.index(0,p)].decode("ascii"),line)
                self.assertEqual(line.count("\n"),1)
                self.assertNotRegex(line[5:],"[%@]")
        self.assertLess(max(hints.HINTS),hints.COUNT)

    def test_changes_only_its_own_areas(self):
        self.assertEqual(hints.target_of(self.out,hints.HOOK),hints.CODE)
        allowed = ((hints.CODE,hints.CODE_END),(hints.TABLE,hints.END),(hints.HOOK,hints.HOOK+4))
        for i,(a,b) in enumerate(zip(self.src,self.out)):
            if a != b and not any(lo <= i < hi for lo,hi in allowed):
                self.fail(f"changed {i:x}")

    def test_refuses_to_run_twice(self):
        with self.assertRaises(ValueError):
            hints.patch(self.out,self.font)


class InsertTests(unittest.TestCase):
    def test_rejects_unknown_references(self):
        src = bytes(0x1000)
        with self.assertRaises(ValueError):
            relocate(src, {0: [0x500]}, [(0, b"a", b"long")])

    def test_shorter_preserves_neighbors(self):
        self.assertEqual(insert(b"Zabc\0Q", [(1, b"abc", b"x")]), b"Zx\0\0\0Q")

    def test_rejects_unsafe_writes(self):
        for rows in ([(0, b"ab", b"abc")], [(0, b"a", b"x")],
                     [(0, b"xy", b"z")], [(0, b"ab", b"a"), (1, b"b", b"y")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                insert(b"ab\0", rows)


if __name__ == "__main__":
    unittest.main()
