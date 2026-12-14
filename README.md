# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **14 December 2026**. The code figures describe commit [`e6f072dca41c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e6f072dca41c416c0e35e5a945ab95a20fc89a0b) (14 December 2026, 02:25 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 42.9% (2,716,412 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.1% (8,409 of 12,914 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`44057e44af4b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/44057e44af4bdb25e7b689eb0e0520ce3c9ca826) (13 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.3% (1,982,039 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.3% (13,835 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`44057e44af4b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/44057e44af4bdb25e7b689eb0e0520ce3c9ca826) (13 December 2026): Compiles; the game run is not live yet (3,242 of 3,242 source files compile, 952 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 39.2% (595,781 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.5% (706,075 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 35.3% (300,808 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 31.9% (169,368 of 531,547 bytes) | `██████░░░░░░░░░░░░░░` |
| Game engine: Common | 52.0% (160,480 of 308,657 bytes) | `██████████░░░░░░░░░░` |
| Game engine: GameNetwork | 59.5% (129,494 of 217,464 bytes) | `████████████░░░░░░░░` |
| GameSpy SDK (online library) | 100.0% (105,336 of 105,372 bytes) | `████████████████████` |
| Platform layer: MilesAudioDevice | 6.2% (3,990 of 64,798 bytes) | `█░░░░░░░░░░░░░░░░░░░` |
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
| [`cfd431eb2e84`](https://github.com/Open-BFME/BFME2-Rebuild/commit/cfd431eb2e848597fe1bc2122743aa4c8c0e9a27) | 13 December 2026, 16:27 UTC | 42.63% | 65.12% (build `44057e4`) | 31.30% | 33.27% |
| [`a1818158fca5`](https://github.com/Open-BFME/BFME2-Rebuild/commit/a1818158fca581c2d17f360ff73fb247850b684f) | 13 December 2026, 16:14 UTC | 42.63% | 65.12% (build `44057e4`) | 31.30% | 33.27% |
| [`f5bbc826015d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f5bbc826015d193373d0ff6067b6ff10ac2448dc) | 13 December 2026, 15:14 UTC | 42.62% | 65.12% (build `44057e4`) | 31.30% | 33.27% |
| [`0318033fd539`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0318033fd539eca26c787249094e959e9adb2545) | 13 December 2026, 15:08 UTC | 42.62% | 65.12% (build `44057e4`) | 31.30% | 33.27% |
| [`31703b6b47d6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/31703b6b47d66b974f42c2465fba00556c46bf12) | 13 December 2026, 14:54 UTC | 42.61% | 65.12% (build `44057e4`) | 31.29% | 33.26% |
| [`5e9b00187760`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5e9b00187760a01eda819bfc47d6b6578599aac7) | 13 December 2026, 14:45 UTC | 42.59% | 65.12% (build `44057e4`) | 31.27% | 33.26% |
| [`6ad8ae61e43d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6ad8ae61e43d7f3f5c3994c8e2ceac72fc933eab) | 13 December 2026, 14:34 UTC | 42.55% | 65.12% (build `44057e4`) | 31.23% | 33.25% |
| [`492fee181ba3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/492fee181ba3c1d19d204bf62b2746c4ba36794f) | 13 December 2026, 14:32 UTC | 42.55% | 65.12% (build `44057e4`) | 31.23% | 33.25% |
| [`3c37da984c39`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3c37da984c39db1df75e560336b7ebb17bb420fc) | 13 December 2026, 14:15 UTC | 42.53% | 65.12% (build `44057e4`) | 31.23% | 33.25% |
| [`e681e84d5a5b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e681e84d5a5b8c3d10c246324e819c263754c313) | 13 December 2026, 14:13 UTC | 42.53% | 65.12% (build `44057e4`) | 31.23% | 33.25% |
| [`c92173df96b0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c92173df96b02436f55d92a85b00b7befcf2f8ec) | 13 December 2026, 14:07 UTC | 42.52% | 65.12% (build `44057e4`) | 31.22% | 33.24% |
| [`9ea55a27ba6b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9ea55a27ba6bfa61c7c2d8e0cff3cb5f87511805) | 13 December 2026, 13:59 UTC | 42.49% | 65.12% (build `44057e4`) | 31.20% | 33.24% |
| [`76ee6648988d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/76ee6648988d8b8c481266e53951a62663164b36) | 13 December 2026, 13:57 UTC | 42.49% | 65.12% (build `44057e4`) | 31.19% | 33.24% |
| [`5b4e4b972283`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5b4e4b972283fcf3a8e06d62b5840e83ba8c71fc) | 13 December 2026, 13:53 UTC | 42.46% | 65.12% (build `44057e4`) | 31.16% | 33.23% |
| [`6599fc0a41e8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6599fc0a41e8b378eb0750ab7644b0dbc53fce29) | 13 December 2026, 13:43 UTC | 42.46% | 65.12% (build `44057e4`) | 31.16% | 33.23% |
| [`4cec3df8a2f3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4cec3df8a2f3e9d2a59fc99c97d535c8d285d279) | 13 December 2026, 13:41 UTC | 42.45% | 65.12% (build `44057e4`) | 31.15% | 33.22% |
| [`30b93f692a64`](https://github.com/Open-BFME/BFME2-Rebuild/commit/30b93f692a6449bcc3a10e9733d887137aaf3397) | 13 December 2026, 13:05 UTC | 42.44% | 65.12% (build `44057e4`) | 31.15% | 33.22% |
| [`5dc3cd155f87`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5dc3cd155f873b0cdca03a61cf5be34c53814854) | 13 December 2026, 13:03 UTC | 42.44% | 65.12% (build `44057e4`) | 31.15% | 33.22% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
