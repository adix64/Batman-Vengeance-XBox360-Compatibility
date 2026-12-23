# Technical notes and provenance

[README](../README.md) · [Installation](INSTALLATION.md) · [Validation](VALIDATION.md)

## The contribution

The upstream PAL controller-capability patch already existed. This project diagnosed why it was not being selected for the supplied executable, corrected the filename in the installation payload, verified the resulting runtime behavior, and documented a deployment that preserves the user's game files.

The reviewed source is [Goatman13/xefu at commit `4a51c759eb87c00b917dbb8519676e62b1576046`](https://github.com/Goatman13/xefu/tree/4a51c759eb87c00b917dbb8519676e62b1576046). Its [config index](https://github.com/Goatman13/xefu/blob/4a51c759eb87c00b917dbb8519676e62b1576046/Configs/readme.md) credits **Elko992** for the Batman configs and documents the correctly spelled PAL identifier. The actual blob filename in that snapshot differs.

| File in the reviewed source / this project | Patch start | Meaning for the tested XBE |
|---|---|---|
| Upstream `55530001.bin` | `0x000DFA70` | NTSC layout; incorrect location here |
| Upstream `55530001_402b6c596a7e4a04.bin` | `0x000DF9E0` | Correct PAL payload, mismatched filename |
| This release `55530001_402B6C596A7E04A0.bin` | `0x000DF9E0` | Correct PAL payload and requested filename |

This finding concerns the pinned snapshot and the downloaded pack examined for this project. A later upstream revision may already contain the corrected name. The payload is byte-identical to the reviewed community PAL config, not a newly invented replacement patch.

## Why the filename matters

The tested signature-capable loader requested the corrected executable-specific name, received a file-not-found result for the misnamed upstream file, and then opened the title-wide NTSC fallback. Local runs using that unmodified selection produced an original Xbox game error and returned to the dashboard.

With the corrected filename, the loader selected the PAL config. Read-only inspection verified both the loaded config bytes and the changed original Xbox instructions in memory. Menus and interactive opening gameplay then worked under the local XeFu/Xenia setup.

The filename identifier is taken from XBE offsets `0x08..0x0F`. Those retained bytes can survive certificate/header edits. They do not prove a pristine retail dump or authenticate the rest of the executable. That is why the exact tested XBE hash is also published and checked by the verifier.

## What the runtime patch does

The target routine validates controller capabilities and returns a boolean. Analysis found restrictive subtype/axis/analog-capability checks, with rejection closing the controller handle. The existing community PAL patch replaces its first four bytes:

```text
Original Xbox address: 0x000DF9E0
Before:                83 EC 1C 56
After:                 B0 01 C3 90    ; mov al,1; ret; nop
```

The function returns success before the restrictive validation. This is a runtime compatibility change; it does not rewrite `default.xbe` or rebuild the ISO. XeFu continues to provide normal controller-state translation.

The NTSC address falls inside this PAL routine after stack setup. Substituting an early return there is not equivalent to patching the PAL entry point. Copying an NTSC config because the title ID matches is therefore unsafe for this binary layout.

No additional timing, floating-point, rendering, pressure, port, or button-remapping patches were added. Local comparisons demonstrated that the normal translation already supplies the tested states correctly.

## Configuration fields

The payload is 34 big-endian DWORDs, 136 bytes total. The original PAL config's fields are preserved:

| Field | Value |
|---|---|
| cfg1 | `0x02000002` |
| cfg3 | `0x000000D8` |
| cfg7 patch count | `4` |
| cfg8 patch pointer | `0x82168CC8` |
| Patch entries | Four one-byte writes at `0xDF9E0..0xDF9E3`: `B0 01 C3 90` |

For format research, see the upstream [config documentation](https://github.com/Goatman13/xefu/blob/4a51c759eb87c00b917dbb8519676e62b1576046/custom_cfg.md). Internal pointers are part of the reviewed loader/config pairing; do not casually transplant the config to another emulator build.

## Known identities

| Object | Bytes | SHA-256 |
|---|---:|---|
| Public PAL config | 136 | `542561b5102f1a894cb4ecd01702e993d3d5586d753f6b4a83df37d346b22f2a` |
| Separately obtained config loader | 663,552 | `a35ae948f5d57fb27c2fc55d34fc43b009aea9ac733c0f858bd4730bd73a6f62` |
| Exact tested `default.xbe` | See local copy | `c61dc8ccccb7c4c85f6dc7cb828c34fc0d3cdc1a00e1a20f912e0f0688d75253` |
| Supplied source ISO, for comparison only | 757,268,480 | `a0a67b5fefca99fe171d16d73c3b8b4c68f3467be4618584f2392fe6dc571600` |

The ISO is already XDVDFS/XISO-style at partition offset zero. All 103 extracted game files were compared against their ISO extents and retained unchanged hashes. ISO-container hash differences can arise from dump format or padding; the supported executable is the more direct identity check for this patch.

## Maintaining this repository

The Git repository intentionally tracks only its public config, original documentation/verifier, selected numeric evidence, and README illustration. A deny-by-default `.gitignore` keeps the adjacent private research workspace out of commits. Never force-add game data or dependencies to bypass it.

To propose support for another revision, provide executable identity information and an accurately bounded test report. Do not copy this patch to an unverified address. The existing results do not establish later-level completeness or universal controller compatibility.
