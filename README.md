<p align="center">
  <img src="assets/banner.svg" alt="Batman: Vengeance — Xbox 360 Compatibility Project" width="100%">
</p>

<p align="center">A carefully matched configuration. An unchanged game. A return to Gotham.</p>

<p align="center">
  <a href="docs/INSTALLATION.md"><strong>Installation guide</strong></a> &nbsp;·&nbsp;
  <a href="docs/TECHNICAL_NOTES.md">How it works</a> &nbsp;·&nbsp;
  <a href="docs/VALIDATION.md">Validation</a> &nbsp;·&nbsp;
  <a href="https://github.com/adix64/Batman-Vengeance-XBox360-Compatibility/issues/new/choose">Report compatibility</a>
</p>

---

<table align="center">
  <tr>
    <td align="center" width="220"><img src="assets/batman-vengeance-xbox-cover.jpg" alt="Batman: Vengeance — original Xbox PAL cover art" width="180"></td>
    <td align="center" width="620">
      <img src="assets/xbox-360-logo.svg" alt="Xbox 360" width="260"><br><br>
      <strong>Original Xbox game. Xbox 360 hardware.</strong><br>
      Community compatibility for a classic Gotham adventure.<br><br>
      <a href="docs/INSTALLATION.md"><strong>Install the configuration →</strong></a><br><br>
      <sub>Independent community project · No game download included</sub>
    </td>
  </tr>
</table>

This independent community project helps owners of **Batman: Vengeance for the original Xbox** run a matching copy on an **already modded Xbox 360**. It packages the existing community PAL compatibility configuration under the correct executable-specific filename, with a precise installation guide and documented validation.

**Your ISO and `default.xbe` do not need patching.** XeFu reads the configuration and applies the compatibility change in memory when the game starts.

> [!IMPORTANT]
> **Match your executable first.** This release targets the PAL code layout identified by title ID `55530001` and filename identifier `402B6C596A7E04A0`. It is not a universal fix for every region or revision. See [supported version](docs/INSTALLATION.md#1-check-your-game-version).

## The small file that matters

```text
Configs/
└── 55530001_402B6C596A7E04A0.bin    136 bytes
```

Install it here:

```text
HddX:\Compatibility\Configs\55530001_402B6C596A7E04A0.bin
```

You also need **XeFu7 with external config-loader support**. Obtain that dependency separately through the community sources linked in the guide. The ordinary XeFu7 executable alone does not read this external file.

## Start here

1. **Check the build.** Compare your extracted `default.xbe` with the [supported identity](docs/INSTALLATION.md#1-check-your-game-version). The optional read-only verifier can do this for you.
2. **Back up** the complete `HddX:\Compatibility\` folder and record any existing XeFu Spoofer selection.
3. **Install the config-capable XeFu7 loader and the config.** Use the [exact source-to-destination steps](docs/INSTALLATION.md#4-install-the-config-loader) in the guide.
4. **Restart and launch your own game.** The documented route uses unchanged extracted files and launches `default.xbe` from Aurora.

**[Follow the complete installation guide →](docs/INSTALLATION.md)**

The guide covers USB/FTP transfer, both loader-selection routes, unchanged ISO extraction, controller checks, manual saving, troubleshooting, and rollback.

## What changed, and why

In the pinned community source reviewed for this project, the PAL configuration bytes were already present. The actual filename contained a transposition: `402b6c596a7e4a04` instead of `402B6C596A7E04A0`. The loader requested the correct identifier, missed that file, and fell back to the generic **NTSC** config. That NTSC patch addresses a different location in this PAL executable.

This project corrects **configuration selection**, preserves the community PAL patch, and documents a repeatable installation. It does not claim authorship of the original patch. **Elko992** is credited for the Batman configurations in the upstream [config index](https://github.com/Goatman13/xefu/blob/4a51c759eb87c00b917dbb8519676e62b1576046/Configs/readme.md).

The four-byte runtime patch bypasses a restrictive controller-capability check. [Technical notes](docs/TECHNICAL_NOTES.md) explain the addresses, config fields, and evidence without distributing game code or emulator executables.

## Running on real hardware

<p align="center">
  <img src="assets/xbox-360-running-batman.png" alt="Photo supplied by adix64: Batman: Vengeance running beside a powered Xbox 360, with its controller in hand" width="920">
</p>

<p align="center"><em>Photo supplied by adix64 from the successful physical-console test.</em></p>

## Validation, with clear scope

| Environment | Result |
|---|---|
| Physical modded Xbox 360 | Maintainer **adix64** reported that the installed setup “works perfectly.” Console model, dashboard version, controller model, and full-playthrough coverage were not recorded. |
| XeFu7 in Xenia Edge | **24/24** comparisons against the running game's original Xbox controller-state buffer passed. Menus, opening rooftop movement, jump, crouch, inventory/back, and basic Episode 0 save/load to the profile menu worked. |
| xemu | Start, A, D-pad navigation, and B menu responses confirmed with the same virtual XInput controller. |

These observations support this particular configuration/build. They do not certify every console setup, later level, combat/gadget context, or game revision. See the [validation report](docs/VALIDATION.md) and [24 recorded comparisons](evidence/controller-translation.json).

## Verify the download

Python 3.9+ is optional; no Python packages are needed:

```powershell
python scripts/verify.py
python scripts/verify.py --xbe "C:\MyGames\Batman Vengeance\default.xbe"
python scripts/verify.py --loader "C:\MyTools\config_loader_xefu7.xex"
```

The script checks hashes and prints the identity it finds. It only reads files. A clean clone contains everything needed to verify the **configuration**, without requiring a game, BIOS, emulator, or personal test workspace.

## Project contents

| Path | Purpose |
|---|---|
| `Configs/` | The single 136-byte, signature-specific PAL config |
| `docs/INSTALLATION.md` | Complete setup, controller/save checks, troubleshooting, and rollback |
| `docs/TECHNICAL_NOTES.md` | Version identity, patch behavior, checksums, and provenance |
| `docs/VALIDATION.md` | Measured local results and the separately reported console result |
| `scripts/verify.py` | Small, dependency-free, read-only integrity checker |
| `evidence/controller-translation.json` | Expected/actual values for the 24 controller-state checks |

**No game ISO, extracted game files, BIOS, emulator binaries, saves, credentials, or personal logs are distributed.** Supply your own legitimate game copy and obtain the emulator dependency separately.

## Credits and independence

Maintained by **[Alex Dinu / adix64](https://github.com/adix64)**. This project's contribution is the diagnosed filename/build mismatch, integration, validation, and installation documentation. The compatibility patch builds on **Elko992's** work, **Goatman13 and the XeFu research contributors**, and the **ConsoleMods** community. Xenia Edge and xemu enabled the local comparisons.

The console photograph was supplied by adix64 and is reproduced unchanged. Original Xbox cover art and the Xbox 360 wordmark identify the game and target platform; their sources and rights are credited in [NOTICE.md](NOTICE.md). No emulator screenshots are used in this presentation.

This is an unofficial preservation and interoperability project. It is not affiliated with or endorsed by DC, Warner Bros., Ubisoft, or Microsoft. Batman and related characters, game artwork, and trademarks belong to their respective owners. Original project documentation and the verification utility are MIT licensed; third-party material is addressed in [NOTICE.md](NOTICE.md).
