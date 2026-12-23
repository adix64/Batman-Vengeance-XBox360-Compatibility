# Validation report

[README](../README.md) · [Installation](INSTALLATION.md) · [Technical notes](TECHNICAL_NOTES.md)

## Physical Xbox 360: maintainer report

After receiving the installation instructions and testing the prepared setup, maintainer **adix64** reported:

> “It works perfectly.”

This is a user-reported success on a physical modded Xbox 360, distinct from the instrumented PC tests below. The maintainer also supplied the [console photograph used in the README](../assets/xbox-360-running-batman.png), showing the console, controller and game in play. Exact hardware revision, dashboard version, controller model, detailed session duration, later-level coverage and a full playthrough were not recorded. No blanket certification is inferred from this report.

## Controlled local comparison

| Setup | Observed result |
|---|---|
| Plain hacked XeFu7 | Original Xbox game error; returned to dashboard by the last logged frame marker 5 |
| Unmodified community config selection | Correct signature-specific file was not found; NTSC generic fallback opened; game error/dashboard return by marker 16 |
| Corrected PAL name, ISO launch in Xenia | Correct config and runtime patch verified; survived a bounded 45-second startup check |
| Corrected PAL name, extracted-folder launch in Xenia | Same verified config/patch; bounded startup plus the interactive checks below |
| xemu with unchanged ISO | Held virtual-controller Start, A, D-pad Right and B produced the expected menu transitions |

Frame markers are log positions, not frame-rate measurements. A clean process exit after a game error was not counted as success. Bounded startup tests were intentionally stopped and were not treated as playthroughs.

Tested PC software: **Xenia Edge 20261211.2**, `edge@52ec7d11c`, and supplied **xemu 0.8.140**, commit `04ff7fb4a750496e311498550bfb8ce5f54b7534`. Xenia used offline network settings and isolated storage. xemu used local BIOS/boot ROM files and separate HDD/EEPROM copies. Those dependencies and private files are not distributed here.

## Runtime verification

Read-only inspection found the loaded 136-byte config at guest PPC `0x82168C90` with the expected SHA-256. Original Xbox code at `0x000DF9E0` began `B0 01 C3 90` after loading. The unrelated NTSC patch location retained its original bytes. The on-disk XBE remained unchanged.

## Controller translation: 24 of 24 comparisons passed

A small local QA XInput controller supplied held states to an isolated emulator copy. Read-only process memory inspection found the game's actual original Xbox `XINPUT_STATE` at guest `0x00850098` in that test instance. Each expected state was compared with this game buffer, not merely with the host API.

| Input | Observed original Xbox result | Checks |
|---|---|---:|
| A/B/X/Y | Corresponding analog face-button byte 255 | 4 |
| LB/RB | White/black respectively, byte 255 | 2 |
| LT/RT, each at 64/180/255 | Exact corresponding trigger value | 6 |
| LX/LY/RX/RY | Exact signed values, separately exercised | 4 |
| D-pad directions | Digital bits 1/2/4/8 | 4 |
| Both stick clicks | Digital bits 64/128 | 2 |
| Back/Start | Digital bits 32/16 | 2 |

The [numeric comparison record](../evidence/controller-translation.json) includes the sent, expected, and actual states. The QA DLL was confined to PC test copies; no driver installation, game-memory write, console file patch, or extra remapping patch was used for these checks.

## Visible game responses in XeFu/Xenia

- Start/A/B/D-pad navigated memory selection, save slots and profile initials.
- A new AAA profile entered the opening film and interactive Episode 0 rooftop.
- Left-stick input changed Batman's position/facing; A produced a visible jump; B produced a visible crouch.
- Start opened equipment/inventory; B backed out and resumed play.
- Back displayed the contextual communicator-unavailable response; A dismissed it.
- Options and the brightness slider responded.
- The main-menu Save Game route completed for Episode 0 / score 0.
- After closing and restarting Xenia, the save hashes were unchanged. The game recognized AAA and loaded the profile to its main menu.

The local PC tests are recorded numerically in this report and its linked comparison data. The README photograph comes from the maintainer's physical-console session, rather than the PC emulator tests.

## Limits worth preserving in future reports

The instrumented tests did not establish later checkpoint progression, resumed playable-level state after load, every combat/gadget context, first-person aiming, every axis direction/value, simultaneous-button combinations, dead zones, all physical-controller behavior, or a full playthrough. The raw X/Y/shoulder/trigger state passes do not by themselves prove their contextual game actions.

Another loader hash, executable revision, console/plugin combination, or title-only fallback needs its own report. The initial successful console report should be expanded with specific hardware and progression observations as they become available.
