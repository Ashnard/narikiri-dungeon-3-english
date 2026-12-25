# Variable-width dialogue

Town tags use a separate hand-drawn compact Latin alphabet in tools/map_labels.py. The renderer adds a one-pixel outline and an underline with the original object palette.

The builder reads the user's B3TJ ROM, using the ASCII map at 0xFFE80 and 16-row glyphs at 0xDDCC4. It removes left bearings and uses the ink width plus one pixel, capped at 12. Space advances four pixels. Small punctuation is original artwork in tools/vwf.py. No external font files are required.

The Thumb patch in tools/vwf.asm uses the zero-filled region at 0xFC0000. The text loop at 0x14F4 saves r7 for a pixel remainder, resets it on line breaks and dispatches both character paths to the new routine. The window keeps its native cell count. Aligned Japanese characters use the existing blitter. Mixed text uses the native bitmap shifted to the current pixel. Entered names are stored in full-width characters, so the routine looks them up in the map at 0xFFE80 and draws the narrow glyph. The full-width space keeps 12 pixels, because battle messages are centered with it. Kana keep their 12-pixel cells. The renderer writes the window's 4bpp tile buffer at 0x03000560, using the game's color lookup at 0x03001464.

Author explicit line breaks. English dialogue allows 216 pixels on the first line and 204 on the last, with 72 reserved per name, enough for six kana. Original byte limits still apply. Menu fonts, graphical text and the name editor are separate work. Check any new message controls before adding them to the script.
