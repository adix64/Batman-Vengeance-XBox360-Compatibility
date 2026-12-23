# Credits, provenance, and scope

## Community work

- **Elko992** is credited for the original Batman: Vengeance NTSC/PAL configurations in the upstream [XeFu config index](https://github.com/Goatman13/xefu/blob/4a51c759eb87c00b917dbb8519676e62b1576046/Configs/readme.md).
- **Goatman13 and the XeFu research contributors** document the emulator configuration format and config-loader installation.
- **ConsoleMods and its contributors** provide community installation documentation and the dependency source used in local testing.
- **Xenia Edge contributors** and **xemu contributors** provide the PC emulation projects used for local validation.
- **Alex Dinu / adix64** maintains this integration: identifying the build/filename selection mismatch, packaging the correctly named existing PAL config, validating the behavior, and documenting installation.

The reviewed upstream snapshot is `Goatman13/xefu` commit `4a51c759eb87c00b917dbb8519676e62b1576046`. The 136-byte payload here is byte-identical to its PAL configuration at `Configs/55530001_402b6c596a7e4a04.bin`, published here under `55530001_402B6C596A7E04A0.bin` to match the tested loader request. This repository does not claim authorship or exclusive ownership of that community configuration.

## Licensing boundaries

The MIT license in `LICENSE` applies to this project's original documentation and read-only verification utility, and original repository housekeeping files. It does **not** relicense third-party configuration material, game imagery, trademarks, game data, BIOS files, or emulator components. An explicit license for the reviewed upstream config material was not identified; its provenance and credits are retained rather than inventing an upstream license grant.

## Image credits

- `assets/xbox-360-running-batman.png`: photograph supplied by **adix64** for this repository, showing the successful physical-console test. Published unchanged. Permission to include it here does not grant others a separate reuse license.
- `assets/batman-vengeance-xbox-cover.jpg`: original Xbox PAL front cover, sourced from the [MobyGames cover archive](https://www.mobygames.com/game/batman-vengeance/cover-art/gameCoverId,154277/) ([image](https://cdn.mobygames.com/covers/4625963-batman-vengeance-xbox-front-cover.jpg)). Original game/cover artwork belongs to its respective rights holders. Included to identify the specific game; the cover image does not establish support for every PAL revision.
- `assets/xbox-360-logo.svg`: Microsoft Xbox 360 wordmark, sourced from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Xbox_360_logo.svg). The source describes it as a simple text/geometric logo and separately flags trademark restrictions. Its use here identifies the target platform and does not imply endorsement.
- `assets/banner.svg`: original, code-authored typographic header for this repository. It incorporates project title text and original geometric decoration, with no copied game artwork or embedded third-party illustration.

The console photo, cover art and Microsoft wordmark are excluded from this project's MIT license. No emulator screenshots or generated character artwork are included in the public presentation.

Batman and related characters and marks belong to their respective rights holders. Xbox and related marks belong to Microsoft. This independent project is not affiliated with or endorsed by DC, Warner Bros., Ubisoft, or Microsoft and grants no right to use their intellectual property in another product.

## Files deliberately absent

The repository contains no game ISO/ROM, extracted game or XBE, BIOS/boot ROM, XeFu/XEX or PC emulator binary, proprietary SDK, personal save, or private testing log. Users supply their own legitimate game copy and obtain the necessary dependency separately. The repository does not host or link to a game download.
