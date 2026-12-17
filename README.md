# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **17 December 2026**. The code figures describe commit [`e91cce086451`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e91cce08645112f6c6263b9f1575264bd909678d) (17 December 2026, 05:31 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 44.0% (2,783,768 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.5% (8,580 of 13,094 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`4773099fc53f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4773099fc53fb3c6dd1249062ec1273944e1ec0b) (17 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.9% (2,021,049 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.7% (14,024 of 41,563 functions)  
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
| Game engine: GameLogic | 41.3% (628,108 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.6% (707,177 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.9% (314,313 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.7% (405,713 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Clean scoreboard

Byte-matched functions whose name comes from an allowlisted evidence family (`N:ledger`, `X:retail PE exports`, `X:proven`, `S:strong`, `L:vendored=`) and has no placeholder shape, split by proof and by placement. The four cells are disjoint and add up to the total. Descriptive (`D:`) names are left out. Policy version 1, checker `8adf605152d6`.

**Clean matched**: `███████░░░░░░░░░░░░░` 33.4% (2,113,150 of 6,333,397 bytes), 14,896 functions

| Cell | Clean matched |
| --- | ---: |
| Proven, in a named file | 20.2% (1,277,374 of 6,333,397 bytes), 9,594 functions |
| Proven, in `src/unk/` | 4.3% (269,437 of 6,333,397 bytes), 2,451 functions |
| Not yet proven, in a named file | 8.1% (510,004 of 6,333,397 bytes), 2,397 functions |
| Not yet proven, in `src/unk/` | 0.9% (56,335 of 6,333,397 bytes), 454 functions |
| Subtotal proven | 24.4% (1,546,811 of 6,333,397 bytes), 12,045 functions |
| Subtotal not yet proven | 8.9% (566,339 of 6,333,397 bytes), 2,851 functions |

Adjusted for emission forcers: historical (nightly 4773099fc53f): not applied to this commit (the retained reference-base projection is not complete and bound). Historical is the normal case; the figure above is unadjusted.

Ceiling of the allowlisted, placeholder-free functions: 63.8% (4,043,503 of 6,333,397 bytes), 19,765 functions (62.2% (3,936,397 of 6,333,397 bytes), 19,673 functions in the 3,241 files the state measures).

Since commit `4d1dc96f7ae6`: 0 functions entered, 0 left, 0 changed proof, 0 changed placement, 0 changed both.

Partial-match drift, in tenths of a percent: 0 lost against the activation snapshot, 0 against each function's best since the last reset. Pull-request holds and refusals: unavailable (only landed commits are measured here).

Functions the original program exports by name: 425 owned by address (35,436 bytes; 266 matched), 419 by their exact name, of 1,964 exports at 1,396 addresses.

Class data members: 0 named from the reviewed table of 22,969 (0.00%; table present), 3,021 still named by their offset, 19,948 with a descriptive name not yet verified.

`include/Draft/` headers: 48 in use as the pull-request check counts them; 46 included directly from outside `include/Draft/`, 2 reached only through other Drafts, 1,858 unused (deferred retirements).

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`e91cce086451`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e91cce08645112f6c6263b9f1575264bd909678d) | 17 December 2026, 05:31 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`4d1dc96f7ae6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4d1dc96f7ae60c1513d14fd2c40999f6e5ffb60d) | 17 December 2026, 05:23 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`b042dc622345`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b042dc622345d4210089b3d67ac94c6a6825a6c1) | 17 December 2026, 03:04 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`fffe65c38618`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fffe65c38618862c412e61d35f8848a7ba4185bd) | 17 December 2026, 02:53 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`ea092b8d31f8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ea092b8d31f8544c16af37f549dc398ff1087e96) | 17 December 2026, 02:46 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`9ea60bcb82a6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9ea60bcb82a664a45c8a56a76c5760ded253db09) | 17 December 2026, 02:39 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`42776f89d86a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/42776f89d86a4d819c99d125b1c02c41a9474b09) | 17 December 2026, 02:36 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`8d1add4edf59`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8d1add4edf594b420a23006ff32385013f1e2801) | 17 December 2026, 02:34 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`988321735024`](https://github.com/Open-BFME/BFME2-Rebuild/commit/988321735024e99225862adb45f4438677a268af) | 17 December 2026, 02:12 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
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

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
