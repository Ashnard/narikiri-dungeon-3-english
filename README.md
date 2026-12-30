# Tales of the World: Narikiri Dungeon 3 - English translation

An unofficial English patch for **Tales of the World: Narikiri Dungeon 3** (Game Boy Advance, Namco, 2005). The story, missions, town talk, legends, menus, items, artes, monsters and title screen are all in English.

**Made with AI:** Anthropic's Claude produced the original translation, code and redrawn graphics under human direction. OpenAI's Codex reviewed and revised the English against the Japanese script for v1.3. The translation still awaits review by a Japanese-speaking human.

**[Download](https://github.com/Ashnard/narikiri-dungeon-3-english/releases)** | [How to patch](#how-to-patch) | [Known limits](#known-limits) | [Report a problem](https://github.com/Ashnard/narikiri-dungeon-3-english/issues)

## What's new in v1.4-beta.1

The enemy data window and Monster Book now show icons for all eight elements. In battle, look for the attack element beside **Atk**, resistances beside **Res** and weaknesses beside **Weak**. The Monster Book uses larger versions of the same symbols. Enemy stats and damage calculations are unchanged.

| Element | Symbol | Element | Symbol |
|---|---|---|---|
| Origin | Diamond-shaped crystal | Earth | Mountain peaks |
| Dark | Crescent and star | Aqua | Water drop |
| Light | Sun | Wind | Gust |
| Thunder | Lightning bolt | Fire | Flame |

For this beta, please report any hard-to-read icons, especially when several appear together. Include the enemy name, screen and a screenshot if possible. See the [changelog](CHANGELOG.md) for earlier changes.

## Screenshots

![Element icons in the enemy data window on the left and the Monster Book on the right](docs/screenshots/elements.png)

These emulator captures use temporary test attributes to show all eight symbols together. The patch keeps each enemy's original attributes.

| Japanese | English |
|:-:|:-:|
| ![Title screen in Japanese](docs/screenshots/title_jp.png) | ![Title screen in English](docs/screenshots/title_en.png) |
| ![Opening scene in Japanese](docs/screenshots/story_jp.png) | ![Opening scene in English](docs/screenshots/story_en.png) |

| | | |
|:-:|:-:|:-:|
| ![Town map](docs/screenshots/town.png) | ![Story scene in the ruins](docs/screenshots/ruins.png) | ![Raine explaining movement](docs/screenshots/tutorial.png) |
| ![Team menu on a mission map](docs/screenshots/menu.png) | ![Battle](docs/screenshots/battle.png) | ![Costume change](docs/screenshots/costume.png) |

## How to patch

You need your own clean dump of the Japanese game (`B3TJ`). No ROM is included.

| | Japanese game | Patched game (v1.4-beta.1) |
|---|---|---|
| Size | 16,777,216 bytes | 16,777,216 bytes |
| CRC32 | `1867CCEF` | `DC11FC31` |
| SHA-1 | `263B5BA40B1E0AFBC2C23F478CC83F794846A47F` | `27CE6F37B1BF69235F12E5E89A3B73764C244384` |

1. Unpack the v1.4-beta.1 ZIP. Start from the clean Japanese game even if you have an earlier English version.
2. Apply the `.bps` file to your dump with [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) (in a browser) or [Floating IPS](https://github.com/Alcaro/Flips).
3. Play the new `.gba` file in an emulator and start a new game. Saves from the Japanese version have not been tested, and its savestates will not work.

## One small addition

On 11 missions you have not cleared yet, the help line for Teams or Outfit has a short hint, such as "A Thief could help here." The original has no such hints. Nothing else about the gameplay is changed.

## Known limits

- Nobody has played the whole game in English in one go. The first five missions were played normally, and the start of the sixth. The later missions, Druaga's Tower and the ending were run in the game with scripts that weakened enemies, moved teams and skipped some steps.
- It was tested in the Mesen emulator only, not on real hardware.
- Some battle and menu names are shortened to fit. Some terms have no confirmed official English spelling.

Found a problem? Please [open an issue](https://github.com/Ashnard/narikiri-dungeon-3-english/issues) with a screenshot and the name of the mission or menu.

## Building from source

You need Python 3.11 or newer, armips v0.11.0 at `tools/armips/armips.exe` and the clean dump at `rom/narikiri3.gba`.

    python -X utf8 tools/check.py          # build and verify the game and the patch
    python -X utf8 tools/test_insert.py    # run the tests
    python -X utf8 tools/release.py        # write the release files to release/

The build writes the game to `build/` under its full title and version, such as `Tales of the World - Narikiri Dungeon 3 (Eng) (v1.4-beta.1).gba`. The version is set in `tools/version.py`.

Dialogue is in `english.json`, names and terms in `glossary.md`, and technical notes in `docs/`.

## Credits

- **Translation and hacking:** [Ashnard](https://github.com/Ashnard)
- **Original game:** Alfa System and Namco

Tools and English text: [MIT licence](LICENSE). The game belongs to its owners. This fan project has no connection to Bandai Namco. Please do not share patched ROMs.
