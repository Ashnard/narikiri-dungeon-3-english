# Localization choices

Use official English Tales names where available, English name order and no honorifics. Prefer full names and natural English wordplay. The title logo is redrawn in English in the original's style. Preserve the Japanese staff credits. Other graphical text remains in scope.

The VWF patch changes the dialogue code. Text that outgrows its slot moves to the BANKS listed in tools/check.py, about 260 KB in all, so do not cut meaning to save bytes. Pointers are changed only inside the ranges listed in tools/check.py. The build stops if a longer line has a reference outside them. Confirm the new site is a text pointer before adding it. Pointers in the scene scripts are found by reading the scripts, so they need no range. CHANCE lists words in sound data that only look like pointers.

Attack names follow the official English Tales names where there is one. The spell is Thunder Blade and the sword arte 剛雷剣 is Thunder Rend. In battle a name may take 140 pixels, in menus 12 letters, and a description 212 pixels. Write ％ in full width. The ring menu says Order because Lineup and Formation do not fit its tiles.

Team titles and bonuses have nine letters. A plus or minus sign stands for up and down. Use matching icons in the enemy data window and Monster Book. Origin uses a crystal, Dark a crescent, Light a sunburst, Thunder a bolt, Earth mountain peaks, Aqua a drop, Wind a gust and Fire a flame.

Use Dr. Brown and Dr. White in full. "Professor" alone is the form of address. The girl's catchphrase is "Tomorrow's always tougher!" The Katz say meow. Max forgets words and says "that thing". Meredy speaks broken English. The two from a hundred days ahead call Caro "flatty".

Mission hints on the deployment page are the one addition to the original text. Keep them to one short, plain line without story spoilers, and only where a hero, costume or item changes something in that mission.

Preserve the subject and tone of the Japanese jokes, including references to chest size. Keep the recurring "flatty" nickname.

The ships are the @D I (the first, stolen in the opening) and the @D II, always with Roman numerals.

The default name of the hero フリオ is "Julio", chosen by the project owner. The girl stays "Caro".

## English terminology references

- [Japanese monster records](https://w.atwiki.jp/talesofdic/pages/7785.html) link プローズヘア to プローズヘアー. The [English Eternia guide](https://gamefaqs.gamespot.com/psp/920817-tales-of-eternia/faqs/25457) lists Pink Hopper with the same 6,500 HP, 229 EXP and 1,320 gald. [Symphonia](https://strategywiki.org/wiki/Tales_of_Symphonia/Enemies) uses Hare for entry 23. Prefer Pink Hopper here because the Narikiri games pair it with Rapid Rabbit as Eternia does.
- [Keele's costume item](https://w.atwiki.jp/talesofdic/pages/27287.html) shortens レオノア百科全書 to レオノアじしょ. Use the name Keele gives the book in the [English Eternia script](https://gamefaqs.gamespot.com/psp/920817-tales-of-eternia/faqs/14256), Leonoa Encyclopedia. The same guide names the treasure dug out of the wall in the Mine of Gnome Colain's Pot, matching [the Japanese item](https://w.atwiki.jp/talesofdic/pages/9317.html).

- Match the [Eternia monster book](https://bloxodes.com/wiki/tales-of-eternia/monsters) by the listed Monster Book number, which differs from the heading number. Entries 116, 176, 177 and 184 are Lakamar, Spirillum, Fungus and Owlfish. The [bilingual monster list](https://www.ffsky.com/article/bc5739_a1281.aspx) pairs カーヴァードイル with Carvadole. Rapid Rbt abbreviates Rapid Rabbit in nine cells.
- Use [Shileska Freedom Army](https://gamefaqs.gamespot.com/psp/920817-tales-of-eternia/faqs/14256) in Max's conversation and Shileska on the badge. Use [Derris Emblem](https://www.neoseeker.com/talesphantasia/faqs/126093-tales-of-phantasia-gba-d.html) for デリスエンブレム, the item associated with Dhaos.
- Use [Yggdrasill](https://gamefaqs.gamespot.com/gamecube/561316-tales-of-symphonia/faqs/31885) in full text. Keep the nine-cell enemy label and eight-cell compact label shorter. The wording of [Dwarven Vow 11](https://en.wikiquote.org/wiki/Tales_of_Symphonia) takes priority over spelling out the number when both must fit in one box.
- Show [Eternal Finality](https://www.neoseeker.com/tales-of-eternia-remastered/Finale), [Indignation Judgment](https://gamefaqs.gamespot.com/boards/561316-tales-of-symphonia/31579766), [Fierce Demon Fang](https://w.atwiki.jp/talesofdic/pages/1628.html) and [Power Seal Pinion](https://tales.neoseeker.com/wiki/Sheena_Arte_List) in full in battle. The menu has twelve cells. Arte 378 names the [hanafuda combination](https://kotobank.jp/word/猪鹿蝶-435438) of boar, deer and butterfly.

## Script review notes

- Use Donies for the flower on Ras's hat and "Miacis to our hearts!" for the Shileska salute. Both appear in the [English Eternia dialogue](https://gamefaqs.gamespot.com/psp/920817-tales-of-eternia/faqs/14256).
- Spell out Blue Crystal Rod in the pickup message. Keep BC Rod and RC Rod in the inventory, with [the expanded names](https://strategywiki.org/wiki/Tales_of_Destiny/Weapons) in their descriptions.
- Preserve the original discrepancy about Druaga's arms. The conversation says six and the next line depends on him having two more arms than the two leads combined. The Japanese monster book specifies eight in entry 155.
- In the duck joke, a leek replaces the earlier orange sauce. The Japanese setup invokes the image of a duck obligingly bringing the leek for its own dinner. The later dream supplies the punchline.
