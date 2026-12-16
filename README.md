# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **16 December 2026**. The code figures describe commit [`436d1da9ad70`](https://github.com/Open-BFME/BFME2-Rebuild/commit/436d1da9ad70bb3652570f774428d2bd2b3eb80d) (16 December 2026, 03:40 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 43.8% (2,772,919 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.5% (8,537 of 13,041 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`21d0c95e4013`](https://github.com/Open-BFME/BFME2-Rebuild/commit/21d0c95e401303e48a6d9a21149b7c938f77027f) (15 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.8% (2,016,783 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.7% (13,998 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`2d6945d38f3b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2d6945d38f3b170ee7b8a905a26b4b36b041bf87) (16 December 2026): The nightly build failed (3,142 of 3,142 source files compile, 963 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 41.2% (626,047 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.6% (707,119 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.5% (311,035 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.2% (181,662 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.0% (160,522 of 308,657 bytes) | `██████████░░░░░░░░░░` |
| Game engine: GameNetwork | 59.5% (129,494 of 217,464 bytes) | `████████████░░░░░░░░` |
| GameSpy SDK (online library) | 100.0% (105,336 of 105,372 bytes) | `████████████████████` |
| Platform layer: MilesAudioDevice | 6.4% (4,175 of 64,798 bytes) | `█░░░░░░░░░░░░░░░░░░░` |
| Lua 4.0.1 (scripting library) | 96.9% (61,576 of 63,532 bytes) | `███████████████████░` |
| FESL (EA online library) | 1.2% (506 of 42,125 bytes) | `░░░░░░░░░░░░░░░░░░░░` |
| STLport 4.6 (C++ library) | 86.4% (28,029 of 32,452 bytes) | `█████████████████░░░` |
| nbench (benchmark library) | 78.1% (20,529 of 26,290 bytes) | `████████████████░░░░` |
| zlib 1.1.4 (compression library) | 100.0% (23,719 of 23,719 bytes) | `████████████████████` |
| ppmalloc 1.26.11 (memory allocator) | 1.0% (147 of 14,445 bytes) | `░░░░░░░░░░░░░░░░░░░░` |
| LZHL 1.0 (compression library) | 99.7% (7,125 of 7,150 bytes) | `████████████████████` |
| Platform layer: Win32Device | 65.3% (1,790 of 2,742 bytes) | `█████████████░░░░░░░` |
| Not yet placed in a named file | 30.6% (404,108 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Clean scoreboard

Byte-matched functions whose name comes from an allowlisted evidence family (`N:ledger`, `X:retail PE exports`, `X:proven`, `S:strong`, `L:vendored=`) and has no placeholder shape, split by proof and by placement. The four cells are disjoint and add up to the total. Descriptive (`D:`) names are left out. Policy version 1, checker `8f7b515cf5cf`.

**Clean matched**: `███████░░░░░░░░░░░░░` 33.3% (2,107,366 of 6,333,397 bytes), 14,860 functions

| Cell | Clean matched |
| --- | ---: |
| Proven, in a named file | 20.1% (1,275,684 of 6,333,397 bytes), 9,586 functions |
| Proven, in `src/unk/` | 4.2% (268,599 of 6,333,397 bytes), 2,433 functions |
| Not yet proven, in a named file | 8.0% (506,748 of 6,333,397 bytes), 2,387 functions |
| Not yet proven, in `src/unk/` | 0.9% (56,335 of 6,333,397 bytes), 454 functions |
| Subtotal proven | 24.4% (1,544,283 of 6,333,397 bytes), 12,019 functions |
| Subtotal not yet proven | 8.9% (563,083 of 6,333,397 bytes), 2,841 functions |

Adjusted for emission forcers: unavailable (no emission-forcers.json for this night). The figure above is unadjusted.

Ceiling of the allowlisted, placeholder-free functions: 63.8% (4,043,503 of 6,333,397 bytes), 19,765 functions (62.2% (3,936,397 of 6,333,397 bytes), 19,673 functions in the 3,241 files the state measures).

Since the previous commit: unavailable (no earlier compatible record (cpb_policy_version and checker must match)).

Partial-match drift, in tenths of a percent: 0 lost against the activation snapshot, 0 against each function's best since the last reset (reset: no earlier tracking record (first card with this series, or a legacy history)). Pull-request holds and refusals: unavailable (only landed commits are measured here).

Functions the original program exports by name: 425 owned by address (35,436 bytes; 262 matched), 419 by their exact name, of 1,964 exports at 1,396 addresses.

Class data members: 0 named from the reviewed table of 22,894 (0.00%; table absent), 3,015 still named by their offset, 19,879 with a descriptive name not yet verified.

`include/Draft/` headers: 48 in use as the pull-request check counts them; 46 included directly from outside `include/Draft/`, 2 reached only through other Drafts, 1,864 unused (deferred retirements).

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`436d1da9ad70`](https://github.com/Open-BFME/BFME2-Rebuild/commit/436d1da9ad70bb3652570f774428d2bd2b3eb80d) | 16 December 2026, 03:40 UTC | 43.78% | 65.46% (build `21d0c95`) | 31.84% | 33.68% |
| [`f1c7421bd820`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f1c7421bd820e223b6873f9416f74e0712ff8bb1) | 15 December 2026, 23:08 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.68% |
| [`e985df2b4f9e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e985df2b4f9e4a657d75c15a3c3156486ac2fbd2) | 15 December 2026, 22:25 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.68% |
| [`30fb0f502fa0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/30fb0f502fa0c334cfb7d6d0fb2d410173c802d0) | 15 December 2026, 21:11 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`3ebc2a1d64c6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3ebc2a1d64c6ada5deffedca59b22f2567715a58) | 15 December 2026, 21:07 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`9bddd88a8130`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9bddd88a81303146b3f2515861cfd6a2925f669e) | 15 December 2026, 20:29 UTC | 43.77% | 65.46% (build `21d0c95`) | 31.83% | 33.67% |
| [`e3e553391744`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e3e55339174432affd92ce273b4676438407fea5) | 15 December 2026, 19:59 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`28d35061373e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/28d35061373e65ef858940c8a576223292267519) | 15 December 2026, 19:52 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`e61039d77ae9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e61039d77ae929d8efc662b65ee346d43945096b) | 15 December 2026, 19:50 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`7a6200c014d8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7a6200c014d8e45df15ede886783b92a1d8204d1) | 15 December 2026, 19:45 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`0714b0c99fd9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0714b0c99fd979ea98a7126c71cfce4f292025b0) | 15 December 2026, 19:41 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`77d61df32a88`](https://github.com/Open-BFME/BFME2-Rebuild/commit/77d61df32a8887b5b236f421346c60ec66b2b629) | 15 December 2026, 19:37 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`fb17b458cab5`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fb17b458cab582241111f4fbc4449a3624f71e1e) | 15 December 2026, 19:33 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`8c7ad17d389d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8c7ad17d389d435d9b2566480bc4427e82e84281) | 15 December 2026, 19:32 UTC | 43.74% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`803ff80a1230`](https://github.com/Open-BFME/BFME2-Rebuild/commit/803ff80a1230d24d9113deca8d40642d18932e8f) | 15 December 2026, 19:21 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.66% |
| [`48ed3bfc17cc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/48ed3bfc17cc691a6aae30afdfe78677076cda50) | 15 December 2026, 19:19 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.65% |
| [`829525d8ae87`](https://github.com/Open-BFME/BFME2-Rebuild/commit/829525d8ae876f705eb766fdf63488307a29f05d) | 15 December 2026, 19:13 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.65% |
| [`0246228b1b52`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0246228b1b5283b4c56bd8bb92e576b15891bc3e) | 15 December 2026, 19:13 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.65% |
| [`c5caa6cd162f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c5caa6cd162f79589a2b32ee9aa2ffaf16b35851) | 15 December 2026, 19:09 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.65% |
| [`61db8891d4e2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/61db8891d4e234e820fd0fc035c7e972641f358b) | 15 December 2026, 18:42 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.82% | 33.65% |
| [`11bb1b04627a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/11bb1b04627aedbd9db14f1e9a207cbbd9103992) | 15 December 2026, 18:35 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.81% | 33.65% |
| [`ba6df49374a2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ba6df49374a2ba912a83f7498e270409ad7fe98f) | 15 December 2026, 18:26 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.81% | 33.65% |
| [`f31ee65cbae4`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f31ee65cbae4c25fa0478b6fb27668b7ff58a8f3) | 15 December 2026, 18:19 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.81% | 33.65% |
| [`767112f4e4b7`](https://github.com/Open-BFME/BFME2-Rebuild/commit/767112f4e4b7a313560b26bf01d9d3743dbe42b4) | 15 December 2026, 18:15 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.81% | 33.65% |
| [`d3a001970b8f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d3a001970b8f8159e4a898d6a6459461e22ca97c) | 15 December 2026, 18:02 UTC | 43.73% | 65.46% (build `21d0c95`) | 31.81% | 33.65% |
| [`637972941007`](https://github.com/Open-BFME/BFME2-Rebuild/commit/637972941007b3e65fb94349c78cb41eed982804) | 15 December 2026, 18:00 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.81% | 33.64% |
| [`316b57e3880c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/316b57e3880c8b74bb6d5b0464bcd1b840e1d299) | 15 December 2026, 17:56 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.81% | 33.63% |
| [`c7ae003eb5f5`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c7ae003eb5f5687b633a42536882aa5e6a910d03) | 15 December 2026, 17:41 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.81% | 33.63% |
| [`b01d1e16db45`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b01d1e16db45f24ec411436749f2bfd762601926) | 15 December 2026, 17:37 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.81% | 33.63% |
| [`b7916f6bbecc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b7916f6bbecc2bb946aa371b296ee35501eb0847) | 15 December 2026, 17:34 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.81% | 33.63% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
