# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **14 December 2026**. The code figures describe commit [`59aeb9ae196f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/59aeb9ae196fcfe374b74e3f37eda53d5a1ddefb) (14 December 2026, 13:11 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 43.5% (2,755,509 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.2% (8,455 of 12,972 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`8f89b4aaf783`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8f89b4aaf783184479bdc05fae26eba6ba3282e6) (14 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.6% (2,002,237 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.5% (13,919 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`8f89b4aaf783`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8f89b4aaf783184479bdc05fae26eba6ba3282e6) (14 December 2026): Compiles; the game run is not live yet (3,242 of 3,242 source files compile, 988 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 40.6% (616,625 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.5% (706,587 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.0% (306,229 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.1% (181,503 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.0% (160,480 of 308,657 bytes) | `██████████░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.4% (401,659 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`59aeb9ae196f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/59aeb9ae196fcfe374b74e3f37eda53d5a1ddefb) | 14 December 2026, 13:11 UTC | 43.51% | 65.18% (build `8f89b4a`) | 31.61% | 33.49% |
| [`9d269900290e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9d269900290ed42d39e1c94dfd6bff998ed9e8c5) | 14 December 2026, 12:42 UTC | 43.48% | 65.18% (build `8f89b4a`) | 31.61% | 33.49% |
| [`ebe3e9430ae3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ebe3e9430ae388f41d02391bded36c3170fae1b0) | 14 December 2026, 12:02 UTC | 43.44% | 65.18% (build `8f89b4a`) | 31.60% | 33.47% |
| [`6e623a9a7a09`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6e623a9a7a09c18470631b2ec79207d886a603a8) | 14 December 2026, 10:48 UTC | 43.44% | 65.18% (build `8f89b4a`) | 31.60% | 33.47% |
| [`515a3f8ac0c2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/515a3f8ac0c2e0d7fc1cdc900167bd78760a7992) | 14 December 2026, 10:24 UTC | 43.32% | 65.18% (build `8f89b4a`) | 31.51% | 33.41% |
| [`5587a0c37506`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5587a0c37506f6692a46f7e3fdadd5f9cdf89a1d) | 14 December 2026, 09:57 UTC | 43.32% | 65.18% (build `8f89b4a`) | 31.51% | 33.41% |
| [`c20577ecad06`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c20577ecad066dd4cbf3642dcbbe7bbfaf26948b) | 14 December 2026, 09:43 UTC | 43.32% | 65.18% (build `8f89b4a`) | 31.51% | 33.41% |
| [`abb7f1e4fe01`](https://github.com/Open-BFME/BFME2-Rebuild/commit/abb7f1e4fe012c6b2110deffb692a93bf1b1f906) | 14 December 2026, 09:07 UTC | 43.12% | 65.18% (build `8f89b4a`) | 31.43% | 33.37% |
| [`79fc03763c35`](https://github.com/Open-BFME/BFME2-Rebuild/commit/79fc03763c35ee21829552da4ec760e40d5c6b96) | 14 December 2026, 08:04 UTC | 43.12% | 65.18% (build `8f89b4a`) | 31.43% | 33.37% |
| [`7d6f3f258c58`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7d6f3f258c58a4774edce98ae98572e97c7110a2) | 14 December 2026, 07:50 UTC | 43.10% | 65.18% (build `8f89b4a`) | 31.43% | 33.36% |
| [`2ce852346111`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2ce8523461113044eea92339b761346772986153) | 14 December 2026, 07:27 UTC | 43.08% | 65.18% (build `8f89b4a`) | 31.43% | 33.36% |
| [`8f89b4aaf783`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8f89b4aaf783184479bdc05fae26eba6ba3282e6) | 14 December 2026, 06:28 UTC | 43.02% | 65.18% | 31.38% | 33.35% |
| [`5aed9057f754`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5aed9057f754cd344ea6e22c4412aa85e6de23b0) | 14 December 2026, 06:19 UTC | 42.98% | 65.12% (build `44057e4`) | 31.37% | 33.34% |
| [`4f858f2f962a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4f858f2f962a6d8dbd9dee7965e85786bd4b4b6b) | 14 December 2026, 06:07 UTC | 42.97% | 65.12% (build `44057e4`) | 31.36% | 33.33% |
| [`857dd577d696`](https://github.com/Open-BFME/BFME2-Rebuild/commit/857dd577d696d621405532deeeef17f164b50df9) | 14 December 2026, 04:55 UTC | 42.95% | 65.12% (build `44057e4`) | 31.35% | 33.31% |
| [`d9bcbb4a6aa8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d9bcbb4a6aa8a85c2bfebe8df9ee92559b5aedb3) | 14 December 2026, 03:05 UTC | 42.94% | 65.12% (build `44057e4`) | 31.34% | 33.30% |
| [`9db64571f434`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9db64571f4344af69b776a77cbacfcf8f9ca88b8) | 14 December 2026, 02:47 UTC | 42.94% | 65.12% (build `44057e4`) | 31.33% | 33.29% |
| [`642d18fa1b49`](https://github.com/Open-BFME/BFME2-Rebuild/commit/642d18fa1b49efbad8bd6977829639f7b13fd3ab) | 14 December 2026, 02:41 UTC | 42.90% | 65.12% (build `44057e4`) | 31.31% | 33.29% |
| [`e6f072dca41c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e6f072dca41c416c0e35e5a945ab95a20fc89a0b) | 14 December 2026, 02:25 UTC | 42.89% | 65.12% (build `44057e4`) | 31.30% | 33.29% |
| [`2e4174beef9f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2e4174beef9f5d6557aa91caab4420c72b81cbc3) | 14 December 2026, 01:55 UTC | 42.83% | 65.12% (build `44057e4`) | 31.28% | 33.27% |
| [`f6273a520c04`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f6273a520c0495ede208ccd317f2c3613ba1c661) | 13 December 2026, 22:15 UTC | 42.66% | 65.12% (build `44057e4`) | 31.21% | 33.19% |
| [`0c6d791f7398`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0c6d791f73981da26a58cc4af48ade7b4af97631) | 13 December 2026, 21:25 UTC | 42.66% | 65.12% (build `44057e4`) | 31.32% | 33.28% |
| [`6e5da727cdfb`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6e5da727cdfb6a130411e1543a806fbcfe2d4926) | 13 December 2026, 21:22 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`84c8c19a2885`](https://github.com/Open-BFME/BFME2-Rebuild/commit/84c8c19a2885d10247e6c6d95d3c94cc1845d2c5) | 13 December 2026, 21:19 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`88a2135676c9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/88a2135676c9f797fe789f467987ac112633bb96) | 13 December 2026, 21:17 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`34214440bca4`](https://github.com/Open-BFME/BFME2-Rebuild/commit/34214440bca42d107444494c45b40efdaa8595e9) | 13 December 2026, 20:41 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`bc1fe5af50b3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/bc1fe5af50b3170f08621bb49358618eabc7cf47) | 13 December 2026, 20:34 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`79a925f15cba`](https://github.com/Open-BFME/BFME2-Rebuild/commit/79a925f15cbae57fc0d63198247390bf84d5f46b) | 13 December 2026, 20:31 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`ccd3b6580a39`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ccd3b6580a3923e661903f86e76873a17dd436c0) | 13 December 2026, 20:06 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.28% |
| [`24bfe383b2a5`](https://github.com/Open-BFME/BFME2-Rebuild/commit/24bfe383b2a5b10c78676092ea5bd2ba56fbf5a2) | 13 December 2026, 17:18 UTC | 42.64% | 65.12% (build `44057e4`) | 31.31% | 33.27% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
