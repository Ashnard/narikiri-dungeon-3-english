# Partial graphics survey

The command archive at 0xE72EE0 contains 28 entries. The first 15 are 64×16 command images. Rebuild their offsets and data up to 0xE74858. Some object groups are stored right to left. tools/commands.py uses the clean Move button background and reconstructs object order after lettering. The preceding three RLE blocks are Mission Start, Victory and Defeat. Preserve the shared palette at 0xE72EC0. The 10-cell team panel now displays its leader's name above the portraits.

The menu archive at 0xF1D734 has a count of 111 and offsets relative to its start. Entry 0 is the label tile sheet at 0xF1D8F4 (raw 4bpp, 32 tiles per row), entries 1 to 34 are LZ77 tile maps and 35 to 107 are RLE sprites. Label colors are 13 fill, 14 outline and 1 shade. Every window uses the border tile 0x291. tools/menu_labels.py moves sprites that no longer fit to 0xFDE000 and updates their offsets.

Mission names are entries 0 to 24 of the 69-entry archive at 0x750A00. Each is two 32x16 sprites, color 6 on outline 1. Order follows the location table at 0xDD239C, except that Rebirth Gate is 8 and its east and west gates are 23 and 24.

The victory and defeat window makes one 16x16 sprite for every two bytes of text, twelve pixels apart (0x08015B74). The original glyph routine at 0x080021A8 reads double-byte characters only and turned English into noise. It now jumps to `slice` in tools/vwf.asm, which draws the whole line and keeps one twelve-pixel slice. A condition can be six pixels wide per byte.

Town labels use the archive at 0x75F474. The location table at 0x1469C8 stores four neighbors followed by x/y. The lookup at 0x146B68 pairs entries 58–72 and 73–87 for left and right 32x16 sprites. Repack the 30 blocks together in [0x7AC6BC,0x7ADD88) and update their relative offsets. Preserve entry 88 (INFO) and palette 57. Edit map_labels.json, rebuild, then run python -X utf8 tools/town_qa.py. The contact sheet follows archive order.

Staff credits stay Japanese by request. The title archive at 0x7B5888 has nine RLE entries. Entries 4 to 6 are the menu choices, drawn by tools/title.py with palette colors 5 (white), 4 (shade) and 1 (outline). Entry 6 is a 64x32 sprite followed by a 32x32 extension. Entry 1 is the logo: the lettering uses tiles 0 to 0x9F with palette 0, and the creature, ribbon, cream backing and 3 use tiles 0xA0 to 0x17F with palette 1, behind it. Entry 7 holds the copyright lines. tools/logo.py draws both and lists the sprite positions. Entry 7 starts 16 bytes earlier than in the original, in space freed by entry 6.

Opening map captions are four BIOS RLE blocks starting at 0x74D160, 0x74DCB8, 0x74EC18 and 0x74FB40. Offsets are relative to the five-entry table at 0x74D148. The fifth entry at 0x7509E0 is the unchanged palette. Each card uses three 64×64 4bpp objects at x=24,88,152 and y=48. Object tiles occupy 0x06010000–0x06015FFF. Edit opening.json and rebuild. tools/opening.py checks bounds and RLE roundtrips.

Cold-boot verification uses Start at frame 1100 and A at 1226. Compare work/qa/cards and work/qa/opening at frames 2000, 2800, 3600 and 4400. All caption bytes matched the generated tiles and the rest of VRAM and palettes matched the earlier build.
