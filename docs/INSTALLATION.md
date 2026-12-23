# Installation guide

**Goal:** run a matching, legitimately owned copy of *Batman: Vengeance* on an already modded Xbox 360, using the community config-capable XeFu7 loader.

Your ISO and game executable stay unchanged. This guide launches the extracted `default.xbe`; direct `.iso` mounting and burned-disc workflows are outside the verified installation route.

**Navigation:** [Version check](#1-check-your-game-version) · [Requirements](#2-check-the-console-and-downloads) · [Back up](#3-back-up-before-replacing-files) · [Loader](#4-install-the-config-loader) · [Config](#5-copy-the-batman-config) · [Game](#6-copy-your-own-unchanged-game) · [Play](#7-restart-launch-and-test) · [Troubleshooting](#troubleshooting) · [Rollback](#rollback)

## 1. Check your game version

This configuration is matched to the following executable:

| Item | Tested value |
|---|---|
| Original Xbox title ID | `55530001` |
| XeFu filename identifier | `402B6C596A7E04A0` |
| Code layout | PAL layout, target routine at original Xbox VA `0x000DF9E0` |
| Exact tested `default.xbe` SHA-256 | `c61dc8ccccb7c4c85f6dc7cb828c34fc0d3cdc1a00e1a20f912e0f0688d75253` |

The filename identifier is the retained eight bytes at XBE file offsets `0x08..0x0F`. It is an executable identifier used by the loader, not a cryptographic key. Region labels alone do not identify a compatible binary. The tested executable's certificate reports region mask `0x7`; it is not presented as a verified pristine retail PAL dump.

If you have extracted `default.xbe`, open a terminal in this repository and run:

```powershell
python scripts/verify.py --xbe "C:\MyGames\Batman Vengeance\default.xbe"
```

The verifier requires the exact tested executable hash for a supported-build pass. A mismatch does not mean your legitimate copy is defective; it means this release has not validated that executable. Keep it unchanged and [open a compatibility report](https://github.com/adix64/Batman-Vengeance-XBox360-Compatibility/issues/new/choose) with the printed title ID, identifier, and hash. Do not upload the game file.

**NTSC or another revision?** Do not rename this PAL file to force it onto a different executable. The upstream [XeFu config index](https://github.com/Goatman13/xefu/blob/4a51c759eb87c00b917dbb8519676e62b1576046/Configs/readme.md) lists a separate generic NTSC Batman configuration. That is a different patch layout and is not the payload of this release.

## 2. Check the console and downloads

You need:

- An **already modded Xbox 360**, a connected internal HDD with `HddX:`, and a file manager such as Aurora.
- A controller connected as **player 1**.
- Your own legitimate game copy, with unchanged extracted files or an Xbox-format ISO to extract.
- This repository: use GitHub **Code → Download ZIP** and extract it, or clone it with Git.
- A complete original Xbox Compatibility installation and the **config-capable XeFu7** dependency, obtained separately.
- A USB drive your console can read, or your established local FTP transfer setup.

The community [ConsoleMods setup guide](https://consolemods.org/wiki/Xbox_360:Original_Xbox_Games) describes the compatibility partition and emulator sets. Obtain the config loader through the linked [Hacked XeFu Pack page](https://consolemods.org/wiki/File:Hacked_Xefu_Pack.7z); it is not included here. Use the non-HUD set corresponding to the tested dependency. Do not assume a file named `xefu7.xex` is the config loader.

The exact loader used for validation was:

```text
Original filename: config_loader_xefu7.xex
Size:              663552 bytes
SHA-256:           a35ae948f5d57fb27c2fc55d34fc43b009aea9ac733c0f858bd4730bd73a6f62
Source revision:   ConsoleMods non-HUD pack, 10 October 2026
```

Optional check on your PC:

```powershell
python scripts/verify.py --loader "C:\MyTools\config_loader_xefu7.xex"
```

A renamed copy has the same hash. A different hash is an unvalidated dependency, not automatically a bad file.

In Aurora's File Manager, look for `HddX:`. **If it is missing, stop this procedure.** Complete the separate compatibility-partition setup first using the community guide. This project does not create partitions, format a disk, install a console exploit, or change firmware.

If `HddX:` exists but `Compatibility` is empty/missing, install the complete dependency set there using its documented layout before proceeding. The tiny Batman config is not a complete emulator installation.

## 3. Back up before replacing files

1. Exit any original Xbox game and return to Aurora.
2. Copy the **entire** `HddX:\Compatibility\` folder to a separate USB/PC backup named `Compatibility-before-Batman`.
3. Check that the backup includes the old `xefu7.xex`, `Configs`, and supporting files.
4. Record any active XeFu Spoofer selection and any dashboard/plugin settings you change for the test.

Keep your existing game installation and saves. No save deletion is required. The backup also protects other original Xbox titles that use the shared XeFu7 loader.

## 4. Install the config loader

Choose **one** route. Route A is the straightforward manual installation. Do not combine it with a Spoofer selection that forces a different emulator.

### Route A — manual, without XeFu Spoofer

1. On your PC, take the separately obtained, verified `config_loader_xefu7.xex`.
2. Copy it to a transfer folder and name that copy **`xefu7.xex`**. Renaming does not change its contents.
3. Transfer that file by USB/File Manager or your established FTP setup to:

   ```text
   HddX:\Compatibility\xefu7.xex
   ```

4. After confirming your backup exists, replace the previous file at that destination.
5. If you already use XeFu Spoofer, reset any forced alternate emulator selection to default for this manual route. Installing Spoofer is not necessary.

This is the [manual route documented by the XeFu research project](https://github.com/Goatman13/xefu#without-xefu-spoofer). Keep all other compatibility files in place.

### Route B — an already installed XeFu Spoofer

Keep the loader named `config_loader_xefu7.xex` in the Compatibility folder and select **Xefu7 with Config Loader** using your existing Spoofer. Its [upstream instructions](https://github.com/Goatman13/xefu#xefu-spoofer) describe this route. Copy the Batman config in the next step exactly as for Route A.

## 5. Copy the Batman config

Copy this repository file:

```text
Configs\55530001_402B6C596A7E04A0.bin
```

to this exact console destination:

```text
HddX:\Compatibility\Configs\55530001_402B6C596A7E04A0.bin
```

Create the `Configs` folder if necessary. If this exact file already exists, back it up before replacing it. The payload is **136 bytes**.

Check the full filename. Windows may hide file extensions: make sure the result is not `.bin.bin` or `.bin.txt`. The historical wrong suffix was `402b6c596a7e4a04`; it is not the same identifier with different capitalization.

Leave unrelated configs alone. With the tested modern loader, this signature-specific file takes priority over an existing generic `55530001.bin`. **Do not rename the PAL payload to `55530001.bin` as a first-line fix.** Older title-only loaders and their wider effect on other Batman revisions are outside this release's recommended route; use the tested signature-capable loader.

For Route A, the relevant destination files now look like this. Supporting emulator files are omitted from this illustration:

```text
HddX:\Compatibility\
├── xefu7.xex                               ← config-capable loader, obtained separately
└── Configs\
    └── 55530001_402B6C596A7E04A0.bin         ← this repository's payload
```

## 6. Copy your own unchanged game

If you already have the matching, unmodified game folder on the console, use it. You do not need a second game download, a patched XBE, or a rebuilt ISO.

If you have only an ISO, keep the original and **extract** it into a new folder. An Xbox-aware tool such as [XboxDev/extract-xiso](https://github.com/XboxDev/extract-xiso#extract--x) can extract an Xbox-format image. Obtain the tool separately. For example, from a folder containing the Windows executable:

```powershell
.\extract-xiso.exe -x "C:\MyBackups\Batman Vengeance.iso" -d "C:\MyGames\Batman Vengeance"
```

This example uses extraction mode, not rewrite mode. Recheck the extracted `default.xbe` with the verifier. A raw dump that the tool cannot parse needs the appropriate extraction workflow for that dump format; changing a file extension is not conversion.

Transfer the **whole extracted game folder**, preserving all subdirectories, to a location such as:

```text
Hdd1:\Games\Batman Vengeance\
├── default.xbe
├── Batman.crc
└── Gamedata\
    └── ...all original subdirectories and files...
```

`Hdd1:` holds the game. `HddX:` holds the emulator/config. These are different destinations. The validated extraction contained 103 files, all unchanged from the supplied image; file count alone is not a build-identity check.

## 7. Restart, launch, and test

1. Fully restart the console after changing compatibility files.
2. Connect your controller as player 1 before launching the game.
3. In Aurora's File Manager, open:

   ```text
   Hdd1:\Games\Batman Vengeance\default.xbe
   ```

4. At the title screen, press **Start**. Select the Xbox hard disk with **A**, then load or create your profile. Use D-pad navigation and **B** to go back.
5. Start a game and reach an interactive scene. A working title screen alone is not a gameplay test.

An Aurora cover entry is optional: after the direct file launch works, add the game folder to your normal scan configuration if desired. Keep the compatibility config on `HddX:` regardless of where Aurora stores the cover entry.

### Controller checks

| Control | Check in the appropriate context |
|---|---|
| Left stick | Move Batman |
| A | Jump/glide; context can change the action in combat |
| B | Duck/block; back out of menus |
| X / Y | Punch / contextual action; check during actual combat or interactions |
| Start | Open equipment/inventory; use B to back out and resume |
| Back | Communicator response; unavailable can be a valid response in the current scene |
| Right stick | Aim in first-person mode when available; unrestricted third-person camera movement is not assumed |
| LT / RT | Camera reset, gadget, or combat functions depending on context; verify with usable equipment |
| LB / RB | Original Xbox white / black respectively; check their actions when ammunition/context permits |

The [original Xbox manual transcription](https://oldgamesdownload.com/manual/batman-vengeance-xbox-manual-english/) describes the context-sensitive controls. The 24 local raw-state checks do not replace these gameplay checks on your console.

### Save and reload

For a manual save, open **Start → Options → Quit Game → Yes**, then choose **Save Game** from the main menu. Select the intended device/slot and confirm an overwrite only for the save you intend to replace. Exit, relaunch, and load it.

The local test saved AAA at Episode 0 / score 0 and loaded its profile menu after restarting the emulator. Verify later checkpoint/progression behavior during your own playthrough.

## Troubleshooting

| Symptom | First checks |
|---|---|
| `HddX:` is missing | Stop and complete the separate backwards-compatibility partition setup. Do not format a drive as an improvised fix. |
| Immediate original Xbox error or dashboard return | Check complete dependency installation, exact loader hash, executable identity, and config filename/path. A generic NTSC config is not suitable for this PAL layout. |
| Start does nothing | Confirm player 1, the config-capable loader route, exact config name and matching XBE. Restart after changes. Recopying an identical file cannot correct a wrong version/address. |
| Config seems ignored | Check `Configs` is under `HddX:\Compatibility`, extensions are not doubled, and Spoofer is not forcing another emulator. |
| Game launches but one action appears missing | Check the manual, game context, equipment and ammunition. First-person aiming is a different context from third-person movement. |
| Save is missing | Check the selected storage device/profile and use the explicit main-menu Save Game route. Keep existing saves while diagnosing. |
| Other original Xbox games stopped working | Restore the previous shared loader or full Compatibility backup; record the conflict before choosing a per-title Spoofer route. |
| Correct files still fail | Consult [ConsoleMods' plugin troubleshooting](https://consolemods.org/wiki/Xbox_360:Original_Xbox_Games#Troubleshooting). Some stealth/HvP2 setups can interfere; use your established temporary plugin-bypass method and record changes. |

For a useful report, include the console/dashboard version, controller/player number, loader route/hash, XBE identity, config hash, and exact failing screen/action. Share descriptions or short evidence captures, **not ROMs, XBEs, BIOS files, emulator binaries, keys, or saves containing personal data**.

## Rollback

1. Exit the game and return to the dashboard.
2. Restore the backed-up `xefu7.xex` to `HddX:\Compatibility\xefu7.xex`, or restore the complete `Compatibility-before-Batman` folder if you changed the base set.
3. Remove only the new `55530001_402B6C596A7E04A0.bin`, or restore its previous backed-up copy if it existed before installation.
4. Restore the XeFu Spoofer selection and dashboard/plugin settings you recorded.
5. Restart the console. Keep your original game and saves.

If you want to stop using this game installation, remove its folder from Aurora's scan path. The original ISO and game data need no reverse patch because this procedure never patches them on disk.
