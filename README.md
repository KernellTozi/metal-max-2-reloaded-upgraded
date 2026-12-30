# Metal Max 2 Reloaded Upgraded

**English** · [日本語](README.ja.md) · [Português](README.pt-BR.md)

![Unofficial gameplay mod](images/cover.png)

Unofficial gameplay mod for **Metal Max 2: Reloaded** (Nintendo DS). It works with the original Japanese game, the English version and the Brazilian Portuguese version.

## Download

There are two ways to use the mod. Choose one:

- **With the installer (Windows, recommended):** [download the installer](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest/download/METAL_MAX_2_RELOADED_UPGRADED_Installer.exe) (15 MB). It detects your ROM, applies the right patch and can set up the emulator.
- **Patch only, without the installer (any system):** [download the three patches](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest/download/METAL_MAX_2_RELOADED_UPGRADED_Patches.zip) (1.6 MB), or just the one for your ROM: [Japanese](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps) · [English](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps) · [Brazilian Portuguese](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps). [How to apply](#patch-only-without-the-installer)

[All files](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest)

![Installer window](images/installer-en.png)

## What it changes

**New character**
- **Drumcan**, from Metal Max 3, can be recruited at Nukka's Bar. He joins at level 5, with his own skills and his transformation into Bladetooth.

**Controls**
- Hold B to run, on foot and in vehicles.
- Hold L for turbo, in battles and in text boxes.
- Press R in battle to turn 3x speed on or off.
- Board vehicles from twice as far away.

**Interface**
- Menus, shops and text are three times as fast.
- The HP of the selected target is shown in battle.
- The skill menu remembers the last skill used by each character.
- Searching an empty spot takes half the time.
- Vending machines sell with a single press, and their prize draw runs at 3x speed.
- The car wash asks only once.

**Progress**
- Reach level 999 with experience alone.
- Each engine modification adds 0.10 t of load capacity and only 0.01 t of weight. In the original game, it added weight and nothing else.

![Drumcan, target HP and 3x speed in battle, Brazilian Portuguese version](images/battle.jpg)

![Drumcan transformed into Bladetooth](images/bladetooth.jpg)

## With the installer

You need 64-bit Windows and your own ROM. **The game is not included.**

1. Open the installer. The flags in the upper corner change the language of the whole program.
2. Select your `.nds` file. The installer detects the version and picks the right patch.
3. With **New installation** selected, choose the folder and one of the modes:
   - **Full installation for Windows (recommended):** downloads the melonDS emulator from its official page, sets it up and creates a desktop shortcut.
   - **Create only the modded game (.nds):** for another emulator or platform. Works offline.

To play in Brazilian Portuguese, the ROM must have our [PT-BR translation v1.0](https://github.com/KernellTozi/metal-max-2-reloaded-pt-br). Apply the translation first, then the mod.

Your ROM is never changed. Windows may warn that the program is unknown, because it has no digital signature. You can compare the file with the published [SHA-256](SHA256.txt).

## Supported ROMs

The file name does not matter. The content must be exactly one of these:

| Version | Size (bytes) | CRC32 | SHA-256 |
| --- | --- | --- | --- |
| Japanese, original | 67,108,864 | `4416E3EC` | `72bc78befd3005901fce222ab10d30171ef0757ed87f05509a16b78823f1c528` |
| English, Metal Dreamers v1.0 | 69,011,968 | `5D1A9686` | `ec19e439fa3734a4cc9ef7defb2c7298e39e4f5525ae426e62a8342866c18047` |
| Brazilian Portuguese, [Kernell Tozi v1.0.0](https://github.com/KernellTozi/metal-max-2-reloaded-pt-br) | 67,223,672 | `634892C2` | `9a4d92eb3f20d58f29aae080def1f3501c45a52e48c05740121ef1d199847057` |

## Patch only, without the installer

The patches are the same ones the installer uses, in BPS format.

1. Download the patch that matches your ROM.
2. Open a BPS patcher: [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/), in the browser, or [Flips](https://github.com/Alcaro/Flips/releases), for Windows and Linux.
3. Select your ROM (`.nds`) and the patch (`.bps`), apply it and save the result as a new `.nds` file. Keep your original ROM.
4. Open the new file in your emulator. We recommend [melonDS](https://melonds.kuribo64.net/).

If the patcher says that the ROM does not match, compare it with the [supported ROMs](#supported-roms). Do not ignore the warning: the game would not work.

| Patch | Apply to | SHA-256 of the result |
| --- | --- | --- |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps) | Japanese | `61af440ccaa6883fecf96af08c391eea6df99482e43fcdb25aaf73bd3d2f5698` |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps) | English | `3d484cf0553440aa2ae090dd47251d204169990f13e023690f47594df71e9f02` |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps) | Brazilian Portuguese | `f7814275aaf5248b3523ece2002b5bdfada3822d0fe6b7058d774f6d85f2b457` |

## Good to know

- To continue a save from the game without the mod, copy the `.sav` file to the new folder and give it the same name as the game. Keep a copy of the original.
- After Drumcan joins your team, that save only works with the mod.
- It was tested on melonDS 1.1. The modded game is larger than 64 MB and was not tested on flashcards or on a real console.

Found a problem? [Open an issue](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/issues), preferably with a screenshot and the version you use.

## Source code

The installer is free software under the [GPL-3.0](LICENSE). The code is in [`installer/`](installer). [How to build](installer/README.md) · [Third-party licenses](installer/licencas/THIRD_PARTY_NOTICES.md)

The license covers the installer code. The mod and its patches follow the [terms of use](#terms-of-use). The game's trademarks and art belong to their owners.

## Terms of use

You are free to do the following, without asking first, as long as you respect the conditions below:

- Modify this mod and publish your own version.
- Include it in translation projects.
- Use it as a base for mods of other games.
- Share it for free on websites, forums and social media.
- Use the installer in your own projects. Its code is open source under GPL-3.0, so you can study it, modify it and adapt it to other games.

**Conditions**

1. **Non-commercial use only.** Selling this mod, versions derived from it or ROMs that contain it is strictly forbidden, directly or indirectly. This includes mini consoles, memory cards, physical media, paid services and commercial bundles. The mod must always reach players for free. This is not negotiable.
2. **Be open about AI.** This project was made with the help of artificial intelligence. If you use it in another project, say so clearly in your documentation and posts. Do not present that part as made entirely by hand.
3. **Keep it collaborative.** If you publish a version based on this mod, make its editable files, scripts and documentation public on GitHub, so others can study and improve it. Do not include the ROM or files extracted from the game. Derived versions must follow these same conditions.
4. **Give credit.** Metal Max 2 Reloaded Upgraded, by Kernell Tozi, developed with the help of artificial intelligence.
5. **Respect third-party rights.** These permissions cover only the original contributions of this project, not the original game, its trademarks and assets, or the work of others. Share only patches and files you are allowed to publish.

The installer's code follows [GPL-3.0](LICENSE) instead of these conditions, but the mod included in it still follows them.

## Credits

- **Kernell Tozi:** mod direction, testing and Brazilian Portuguese translation. Programming and installer made with artificial intelligence (Claude).
- **Metal Dreamers:** English translation of the game, which is their work and property. This mod is not affiliated with the team.
- **[melonDS](https://melonds.kuribo64.net/):** maintained by its own team.

Non-profit fan work. Metal Max 2: Reloaded, Metal Max 3 and their characters belong to their owners. Do not sell it or distribute it together with the ROM.
