# Initial ROM survey

The first mission begins with event references at 0x148E88. The Raine tutorial starts at 0x16E740. Two strings (0x16E9A8 and 0x16EA80) use a tab for indentation after the newline. The inventory explicitly allows these and escapes tabs on export. Dialogue longer than its original slot can use aligned storage in the BANKS of tools/check.py when every reference is in the approved ranges in tools/check.py. The two objective strings at 0x1126BC and 0x112688 are in place. The defeat condition is shared with other missions.

The Lua probe logs each event string at 0x080C7668, before player names are substituted. It cannot check graphical text, inputs, text outside that routine or the visual result of substitutions. Inspect the screenshots in addition to checking the log.

0x080C760E sets the speaker window width in eight-pixel cells. 0x080C7628 calls the tile renderer with the compact name. The 94 records at 0xEC7944 use offset +4 for the compact name and +12 for a hidden identity or alias. Leave the RAM alias and ??? pointers intact. The English pool starts at 0xFC2000. IDs 43 and 44 read editable player names from RAM. IDs 49 and 50 use a prefixed copy. Player defaults come from both tables at 0x741DC4 and 0x741DD0.

The formatter at 0x080025CC accepts %c %d %g %h %k %l %r %s %t %x %G and %%. It silently drops a percent sign followed by anything else, so "30% of" lost two characters. Write a full-width ％ in descriptions. In the eight-pixel font, voicing marks take no cell of their own, so do not count them when matching widths.

The shop lists get item records from 0x080065BC and print the price from cell 10 or 11. Their two calls (0xD1748, 0xD908A) go to a copy of that lookup at 0x1C25B8, which uses the short-name table.

Name entry uses page byte +0x14 in the editor state. At 0xD6022 the patch initializes it to 2 before the first call to 0x080D63E0. This selects the Latin display rows at 0x08F1D6DC and input map at 0x081C2AA4. The page switching handlers remain unchanged.

TOWNARIKIRI3, B3TJ, 16 MiB. Four-byte aligned little-endian GBA addresses point at null-terminated CP932 strings. For example, 0x1AAEC4 holds 0x081AB8D4. The opening lab event references text in descending order. Newlines are 0A. Preserve @B and @D for names and %k for page waits.

The inventory scans all aligned words for targets in [0x100000,0x1D0000). Its 8,277 candidates include keyboard tables and alternate names. It misses unreferenced text, ASCII-only strings, long strings and other encodings. Never automatically repoint these matches. No free space is verified.

Full-width default names start at 0x741DD0. Speaker records near 0xEC7CA0 have a 20-byte stride with separate full and compact names. Changing just the full forms leaves name entry in Japanese. Original dialogue advances by 12 pixels even for ASCII. The English build uses [pixel widths](../fonts.md).

The attack table at 0x741DC8 has 391 records of 20 bytes: menu name, battle name, description and eight data bytes. 0x08006E3C returns either name. 0x08016528 shows a battle message and 0x080167B0 centers it by counting letters, so tools/battle.asm replaces that. 0x080CA550 draws a description and skipped the line break from 36 bytes on. The battle status line gives each ally seven cells and the enemies nine. The four ring menu labels are eight sprites each, listed from 0x7C1DDC, with letters at 0xD38A3C.

The monster book table at 0x1BE848 has 156 records of eight bytes: the picture's position, then the text address. 0x080CE12C draws the text in the two-line message window. Team titles are listed from 0x743CFC and bonuses from 0x743CB0, both in windows of nine cells. The 58 team records at 0x10D1D0 pick them, with the title number at +10 and the bonus at +12. 0x080CC5BC picks an element disc, which is a sprite in the archive at 0xF1D734. Scene 469 gets its name from 0x080C50D0. The treasure and objective quotes at 0xDD55A0 and 0xDD5708 are unused placeholders.

Some lines are printed by several calls to 0x08001660. Each call starts on a new 12-pixel cell and wipes the end of the piece before it. tools/joins.py merges the item name and count (0x080CC756 and 0x080CC8D2) and the arte name and cost (0x080CC67A) into one call. The arte line at 0x080CA590 keeps its separate calls, so its pieces end in at least 12 blank pixels.

## Element icons

Keep the order in `tools/elements.py` aligned with the game's bit positions. From bit 0 to bit 7 these are Origin, Dark, Light, Thunder, Earth, Aqua, Wind and Fire.

- **Enemy data.** The original codes 0x80–0x87 at 0x7C1926 select cells 0x1A4–0x1AB through the table at 0x7C1938. Background 440 maps those cells to tiles 0xBB–0xC2. `tools/enemies.py` replaces only those eight 8bpp tiles in the decompressed sheet, then repacks the sheet at 0xD86384. Each 7×7 design leaves one column and one row blank. The colors use the existing background palette.
- **Monster Book.** `tools/menu_labels.py` maps each element by name to its sprite and palette. The archive order differs from battle order. The 16×16 designs sit at (4,4) inside the original 24-pixel discs. Preserve the rim and transparency. If a compressed sprite outgrows its slot, the builder updates its archive pointer.

To check a build, run `tools/check.py` and `tools/test_insert.py`, then compare the two screens with [the Mesen captures](../screenshots/elements.png). The comparison puts Origin through Thunder under resistance and Earth through Fire under weakness. These groupings are for display testing only.
