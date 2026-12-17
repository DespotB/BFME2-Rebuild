# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **17 December 2026**. The code figures describe commit [`7c5acc6e94f9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7c5acc6e94f99a05ea73b4ccf9e03f255aec1c92) (17 December 2026, 13:13 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 44.0% (2,786,003 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.5% (8,580 of 13,094 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`4773099fc53f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4773099fc53fb3c6dd1249062ec1273944e1ec0b) (17 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 32.0% (2,028,015 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.8% (14,055 of 41,563 functions)  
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
| Game engine: GameLogic | 41.5% (630,261 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.6% (707,177 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.9% (314,330 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.3% (182,459 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.2% (161,036 of 308,657 bytes) | `██████████░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.7% (405,752 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Clean scoreboard

Byte-matched functions whose name comes from an allowlisted evidence family (`N:ledger`, `X:retail PE exports`, `X:proven`, `S:strong`, `L:vendored=`) and has no placeholder shape, split by proof and by placement. The four cells are disjoint and add up to the total. Descriptive (`D:`) names are left out. Policy version 1, checker `8adf605152d6`.

**Clean matched**: `███████░░░░░░░░░░░░░` 33.4% (2,114,598 of 6,333,397 bytes), 14,901 functions

| Cell | Clean matched |
| --- | ---: |
| Proven, in a named file | 20.2% (1,282,343 of 6,333,397 bytes), 9,616 functions |
| Proven, in `src/unk/` | 4.3% (269,610 of 6,333,397 bytes), 2,453 functions |
| Not yet proven, in a named file | 8.0% (506,474 of 6,333,397 bytes), 2,379 functions |
| Not yet proven, in `src/unk/` | 0.9% (56,171 of 6,333,397 bytes), 453 functions |
| Subtotal proven | 24.5% (1,551,953 of 6,333,397 bytes), 12,069 functions |
| Subtotal not yet proven | 8.9% (562,645 of 6,333,397 bytes), 2,832 functions |

Adjusted for emission forcers: historical (nightly 4773099fc53f): not applied to this commit (the retained reference-base projection is not complete and bound). Historical is the normal case; the figure above is unadjusted.

Ceiling of the allowlisted, placeholder-free functions: 63.8% (4,043,503 of 6,333,397 bytes), 19,765 functions (62.2% (3,936,397 of 6,333,397 bytes), 19,673 functions in the 3,241 files the state measures).

Since commit `0bae64a7edfd`: 0 functions entered, 0 left, 0 changed proof, 0 changed placement, 0 changed both.

Partial-match drift, in tenths of a percent: 0 lost against the activation snapshot, 0 against each function's best since the last reset. Pull-request holds and refusals: unavailable (only landed commits are measured here).

Functions the original program exports by name: 425 owned by address (35,436 bytes; 266 matched), 419 by their exact name, of 1,964 exports at 1,396 addresses.

Class data members: 0 named from the reviewed table of 22,969 (0.00%; table present), 3,021 still named by their offset, 19,948 with a descriptive name not yet verified.

`include/Draft/` headers: 48 in use as the pull-request check counts them; 46 included directly from outside `include/Draft/`, 2 reached only through other Drafts, 1,858 unused (deferred retirements).

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`7c5acc6e94f9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7c5acc6e94f99a05ea73b4ccf9e03f255aec1c92) | 17 December 2026, 13:13 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`0bae64a7edfd`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0bae64a7edfd5af2bde141163ae6fb6069479f88) | 17 December 2026, 12:48 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`39c17c697bdc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/39c17c697bdc687c47106a6d98d790cce8b8506c) | 17 December 2026, 12:48 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`b48c1630bb3c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b48c1630bb3c79264880ca4ba9fef4d95bc4b125) | 17 December 2026, 11:49 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`73c298a6b421`](https://github.com/Open-BFME/BFME2-Rebuild/commit/73c298a6b421892e0ef3954b61292279e7a47b2d) | 17 December 2026, 11:48 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`fb43e1cb2320`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fb43e1cb2320a29abcfb46aeabddf287489672c0) | 17 December 2026, 11:18 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`11e94e6220da`](https://github.com/Open-BFME/BFME2-Rebuild/commit/11e94e6220da16646f2e442d862f5a399a9ff9ea) | 17 December 2026, 11:18 UTC | 43.98% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`2e1af40ea8f3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2e1af40ea8f39f0486588f9099b1c8d82c5c2f4e) | 17 December 2026, 08:58 UTC | 43.98% | 65.53% (build `4773099`) | 32.01% | 33.81% |
| [`25adf185f68e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/25adf185f68eace73620970014f000a4f49b7ddb) | 17 December 2026, 07:32 UTC | 43.98% | 65.53% (build `4773099`) | 32.01% | 33.81% |
| [`b7e7050fe142`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b7e7050fe142a9d235d4ad535b9474f29b138f36) | 17 December 2026, 07:29 UTC | 43.98% | 65.53% (build `4773099`) | 32.01% | 33.81% |
| [`c81e3c8b2815`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c81e3c8b28159f5bf3845ac6c8b2ac0dcc239f50) | 17 December 2026, 07:21 UTC | 43.98% | 65.53% (build `4773099`) | 31.97% | 33.80% |
| [`cd2a79be1d62`](https://github.com/Open-BFME/BFME2-Rebuild/commit/cd2a79be1d62ae4c5a7ec9f5ab4959695f916de9) | 17 December 2026, 07:14 UTC | 43.96% | 65.53% (build `4773099`) | 31.97% | 33.80% |
| [`3953e77b805a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3953e77b805aa21570e92c7dcf010b4aec1ff22a) | 17 December 2026, 07:10 UTC | 43.96% | 65.53% (build `4773099`) | 31.97% | 33.80% |
| [`7a24097a7c93`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7a24097a7c932c18bc5b53ae133ba1bedb2d67f8) | 17 December 2026, 07:08 UTC | 43.96% | 65.53% (build `4773099`) | 31.96% | 33.78% |
| [`528b7ca567fe`](https://github.com/Open-BFME/BFME2-Rebuild/commit/528b7ca567fe5938eff4d85f9ceeb548008b1385) | 17 December 2026, 07:01 UTC | 43.96% | 65.53% (build `4773099`) | 31.95% | 33.78% |
| [`b93295f8785d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b93295f8785daf26e31c3c7c34c6f6f4e2583d8a) | 17 December 2026, 06:59 UTC | 43.96% | 65.53% (build `4773099`) | 31.95% | 33.78% |
| [`eb1f77496b1a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/eb1f77496b1aae6e04c95a6b57768bcbfa4c9e24) | 17 December 2026, 06:51 UTC | 43.96% | 65.53% (build `4773099`) | 31.92% | 33.76% |
| [`0a46084288df`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0a46084288dfb1a1a91b16da0cb947ce25bca199) | 17 December 2026, 06:12 UTC | 43.96% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`037c12f93a47`](https://github.com/Open-BFME/BFME2-Rebuild/commit/037c12f93a47c12b0928849a291334e0b5282b13) | 17 December 2026, 06:08 UTC | 43.96% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`8d695ce8aab3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8d695ce8aab371c663ff0cd0fff620a9bfb43655) | 17 December 2026, 05:42 UTC | 43.96% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`ae06ca722f87`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ae06ca722f87f3c8585badbf0afdabd5ca13dc6c) | 17 December 2026, 05:39 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`e91cce086451`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e91cce08645112f6c6263b9f1575264bd909678d) | 17 December 2026, 05:31 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`4d1dc96f7ae6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4d1dc96f7ae60c1513d14fd2c40999f6e5ffb60d) | 17 December 2026, 05:23 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`b042dc622345`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b042dc622345d4210089b3d67ac94c6a6825a6c1) | 17 December 2026, 03:04 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`fffe65c38618`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fffe65c38618862c412e61d35f8848a7ba4185bd) | 17 December 2026, 02:53 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.74% |
| [`ea092b8d31f8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ea092b8d31f8544c16af37f549dc398ff1087e96) | 17 December 2026, 02:46 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`9ea60bcb82a6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9ea60bcb82a664a45c8a56a76c5760ded253db09) | 17 December 2026, 02:39 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`42776f89d86a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/42776f89d86a4d819c99d125b1c02c41a9474b09) | 17 December 2026, 02:36 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`8d1add4edf59`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8d1add4edf594b420a23006ff32385013f1e2801) | 17 December 2026, 02:34 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |
| [`988321735024`](https://github.com/Open-BFME/BFME2-Rebuild/commit/988321735024e99225862adb45f4438677a268af) | 17 December 2026, 02:12 UTC | 43.95% | 65.53% (build `4773099`) | 31.91% | 33.73% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
