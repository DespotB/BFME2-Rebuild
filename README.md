# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **17 December 2026**. The code figures describe commit [`7f476c94e6bd`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7f476c94e6bd2544f45e177437f3ee865f5df2b7) (17 December 2026, 01:38 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 43.9% (2,782,977 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.5% (8,580 of 13,094 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`4773099fc53f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4773099fc53fb3c6dd1249062ec1273944e1ec0b) (17 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.9% (2,020,513 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.7% (14,019 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`4773099fc53f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4773099fc53fb3c6dd1249062ec1273944e1ec0b) (17 December 2026): Compiles; the game run is not live yet (3,242 of 3,242 source files compile, 1,006 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 41.3% (628,013 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.6% (707,143 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.9% (313,828 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.3% (182,459 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.2% (161,010 of 308,657 bytes) | `██████████░░░░░░░░░░` |
| Game engine: GameNetwork | 59.6% (129,500 of 217,464 bytes) | `████████████░░░░░░░░` |
| GameSpy SDK (online library) | 100.0% (105,336 of 105,372 bytes) | `████████████████████` |
| Platform layer: MilesAudioDevice | 6.4% (4,175 of 64,798 bytes) | `█░░░░░░░░░░░░░░░░░░░` |
| Lua 4.0.1 (scripting library) | 96.9% (61,576 of 63,532 bytes) | `███████████████████░` |
| FESL (EA online library) | 7.2% (3,051 of 42,125 bytes) | `█░░░░░░░░░░░░░░░░░░░` |
| STLport 4.6 (C++ library) | 86.4% (28,029 of 32,452 bytes) | `█████████████████░░░` |
| nbench (benchmark library) | 78.1% (20,540 of 26,290 bytes) | `████████████████░░░░` |
| zlib 1.1.4 (compression library) | 100.0% (23,719 of 23,719 bytes) | `████████████████████` |
| ppmalloc 1.26.11 (memory allocator) | 1.0% (147 of 14,445 bytes) | `░░░░░░░░░░░░░░░░░░░░` |
| LZHL 1.0 (compression library) | 99.7% (7,125 of 7,150 bytes) | `████████████████████` |
| Platform layer: Win32Device | 65.3% (1,790 of 2,742 bytes) | `█████████████░░░░░░░` |
| Not yet placed in a named file | 30.7% (405,536 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Clean scoreboard

Byte-matched functions whose name comes from an allowlisted evidence family (`N:ledger`, `X:retail PE exports`, `X:proven`, `S:strong`, `L:vendored=`) and has no placeholder shape, split by proof and by placement. The four cells are disjoint and add up to the total. Descriptive (`D:`) names are left out. Policy version 1, checker `8adf605152d6`.

**Clean matched**: `███████░░░░░░░░░░░░░` 33.4% (2,112,750 of 6,333,397 bytes), 14,892 functions

| Cell | Clean matched |
| --- | ---: |
| Proven, in a named file | 20.2% (1,277,069 of 6,333,397 bytes), 9,592 functions |
| Proven, in `src/unk/` | 4.3% (269,437 of 6,333,397 bytes), 2,451 functions |
| Not yet proven, in a named file | 8.1% (509,909 of 6,333,397 bytes), 2,395 functions |
| Not yet proven, in `src/unk/` | 0.9% (56,335 of 6,333,397 bytes), 454 functions |
| Subtotal proven | 24.4% (1,546,506 of 6,333,397 bytes), 12,043 functions |
| Subtotal not yet proven | 8.9% (566,244 of 6,333,397 bytes), 2,849 functions |

Adjusted for emission forcers: historical (nightly 4773099fc53f): not applied to this commit (the retained reference-base projection is not complete and bound). Historical is the normal case; the figure above is unadjusted.

Ceiling of the allowlisted, placeholder-free functions: 63.8% (4,043,503 of 6,333,397 bytes), 19,765 functions (62.2% (3,936,397 of 6,333,397 bytes), 19,673 functions in the 3,241 files the state measures).

Since the previous commit: unavailable (no earlier compatible record (cpb_policy_version and checker must match)).

Partial-match drift, in tenths of a percent: 0 lost against the activation snapshot, 0 against each function's best since the last reset (reset: checker changed). Pull-request holds and refusals: unavailable (only landed commits are measured here).

Functions the original program exports by name: 425 owned by address (35,436 bytes; 266 matched), 419 by their exact name, of 1,964 exports at 1,396 addresses.

Class data members: 0 named from the reviewed table of 22,969 (0.00%; table present), 3,021 still named by their offset, 19,948 with a descriptive name not yet verified.

`include/Draft/` headers: 48 in use as the pull-request check counts them; 46 included directly from outside `include/Draft/`, 2 reached only through other Drafts, 1,858 unused (deferred retirements).

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`7f476c94e6bd`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7f476c94e6bd2544f45e177437f3ee865f5df2b7) | 17 December 2026, 01:38 UTC | 43.94% | 65.53% (build `4773099`) | 31.90% | 33.73% |
| [`2c924f256535`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2c924f25653527ed66bf62c04d6cf220f043d12c) | 16 December 2026, 19:37 UTC | 43.93% | 65.53% (build `4773099`) | 31.89% | 33.72% |
| [`15bdf0b087e9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/15bdf0b087e9102abac3bb25b1331ce34b5a9d02) | 16 December 2026, 18:18 UTC | 43.92% | 65.46% (build `21d0c95`) | 31.89% | 33.72% |
| [`0470efc3ef49`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0470efc3ef498e7f4a078c6adeb8f43f29d2a8e1) | 16 December 2026, 18:12 UTC | 43.92% | 65.46% (build `21d0c95`) | 31.88% | 33.72% |
| [`139cf37caa5e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/139cf37caa5e53dceabf74d0901d4eccf8ce4d4b) | 16 December 2026, 17:58 UTC | 43.92% | 65.46% (build `21d0c95`) | 31.88% | 33.72% |
| [`a6e2efd28b60`](https://github.com/Open-BFME/BFME2-Rebuild/commit/a6e2efd28b60fd3878b92818ac0b1a9e845ec01c) | 16 December 2026, 17:49 UTC | 43.92% | 65.46% (build `21d0c95`) | 31.88% | 33.72% |
| [`c41689704866`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c41689704866a766f999d6e3175cc64696484acd) | 16 December 2026, 17:45 UTC | 43.91% | 65.46% (build `21d0c95`) | 31.88% | 33.72% |
| [`c551c92cf2b7`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c551c92cf2b7e8ca16d511e358ec93c0642bc8a7) | 16 December 2026, 17:42 UTC | 43.91% | 65.46% (build `21d0c95`) | 31.88% | 33.72% |
| [`f31c22b6c0d6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f31c22b6c0d68ae1d0f0094c8d7d843d7f2692fe) | 16 December 2026, 17:32 UTC | 43.91% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`0e23b699c51a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0e23b699c51ad8ac3964db86a1b36970dbca8dbd) | 16 December 2026, 14:58 UTC | 43.91% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`ac576294589a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ac576294589af2acbb9debeb3db293d1dc2d0357) | 16 December 2026, 14:41 UTC | 43.91% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`cb48b3b4f931`](https://github.com/Open-BFME/BFME2-Rebuild/commit/cb48b3b4f9317483c2727638e1f45b74ab49ad91) | 16 December 2026, 14:19 UTC | 43.90% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`9f83485d9b73`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9f83485d9b736c6c20ba878f1c19a84e281b5fd7) | 16 December 2026, 14:13 UTC | 43.90% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`32f0bd9ce61d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/32f0bd9ce61dcf7b342e574488cf3c8816e6ca02) | 16 December 2026, 14:03 UTC | 43.90% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`2aeca9690a86`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2aeca9690a86fbb84a3b182aedd7ad940f6f7a75) | 16 December 2026, 14:01 UTC | 43.90% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`ccbeba2abc54`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ccbeba2abc54e06b47d128cc0f7f4f3e2a95947b) | 16 December 2026, 12:47 UTC | 43.90% | 65.46% (build `21d0c95`) | 31.88% | 33.71% |
| [`1bbc8e348752`](https://github.com/Open-BFME/BFME2-Rebuild/commit/1bbc8e34875286c916da5d388f787d3d5f23f2ed) | 16 December 2026, 12:45 UTC | 43.89% | 65.46% (build `21d0c95`) | 31.87% | 33.70% |
| [`ae34f967fd8d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ae34f967fd8dbf5c0864581c9fda3c642b412f52) | 16 December 2026, 12:21 UTC | 43.89% | 65.46% (build `21d0c95`) | 31.86% | 33.70% |
| [`baf23d164d9f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/baf23d164d9fc37f0a04a95774f609bfc413137c) | 16 December 2026, 11:11 UTC | 43.89% | 65.46% (build `21d0c95`) | 31.86% | 33.70% |
| [`ad23a7b3d770`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ad23a7b3d770f3450cc22e0e1dbe3721999fb091) | 16 December 2026, 10:27 UTC | 43.88% | 65.46% (build `21d0c95`) | 31.86% | 33.70% |
| [`5e01a9fc94b3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5e01a9fc94b33e8177aa86103e2bc6442748b475) | 16 December 2026, 09:33 UTC | 43.88% | 65.46% (build `21d0c95`) | 31.86% | 33.70% |
| [`faf0def5562a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/faf0def5562a6b097ed44fc1dcce20354f8392c8) | 16 December 2026, 08:08 UTC | 43.88% | 65.46% (build `21d0c95`) | 31.86% | 33.69% |
| [`c5bc53d59ffd`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c5bc53d59ffd70d6be26f9039ec19b1af5c246f6) | 16 December 2026, 08:01 UTC | 43.87% | 65.46% (build `21d0c95`) | 31.85% | 33.69% |
| [`436d1da9ad70`](https://github.com/Open-BFME/BFME2-Rebuild/commit/436d1da9ad70bb3652570f774428d2bd2b3eb80d) | 16 December 2026, 03:40 UTC | 43.78% | 65.46% (build `21d0c95`) | 31.84% | 33.68% |
| [`f1c7421bd820`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f1c7421bd820e223b6873f9416f74e0712ff8bb1) | 15 December 2026, 23:08 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.68% |
| [`e985df2b4f9e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e985df2b4f9e4a657d75c15a3c3156486ac2fbd2) | 15 December 2026, 22:25 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.68% |
| [`30fb0f502fa0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/30fb0f502fa0c334cfb7d6d0fb2d410173c802d0) | 15 December 2026, 21:11 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`3ebc2a1d64c6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3ebc2a1d64c6ada5deffedca59b22f2567715a58) | 15 December 2026, 21:07 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`9bddd88a8130`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9bddd88a81303146b3f2515861cfd6a2925f669e) | 15 December 2026, 20:29 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`e3e553391744`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e3e55339174432affd92ce273b4676438407fea5) | 15 December 2026, 19:59 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
