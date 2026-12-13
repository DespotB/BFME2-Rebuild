# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **13 December 2026**. The code figures describe commit [`6599fc0a41e8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6599fc0a41e8b378eb0750ab7644b0dbc53fce29) (13 December 2026, 13:43 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `████████░░░░░░░░░░░░` 42.5% (2,689,055 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.1% (8,409 of 12,914 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`44057e44af4b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/44057e44af4bdb25e7b689eb0e0520ce3c9ca826) (13 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.2% (1,973,630 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.2% (13,811 of 41,563 functions)  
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
| Game engine: GameLogic | 38.9% (590,900 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 63.9% (699,892 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 34.7% (295,315 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 31.6% (167,810 of 531,547 bytes) | `██████░░░░░░░░░░░░░░` |
| Game engine: Common | 51.3% (158,369 of 308,657 bytes) | `██████████░░░░░░░░░░` |
| Game engine: GameNetwork | 59.5% (129,378 of 217,464 bytes) | `████████████░░░░░░░░` |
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
| Not yet placed in a named file | 29.8% (394,644 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`6599fc0a41e8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6599fc0a41e8b378eb0750ab7644b0dbc53fce29) | 13 December 2026, 13:43 UTC | 42.46% | 65.12% (build `44057e4`) | 31.16% | 33.23% |
| [`4cec3df8a2f3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/4cec3df8a2f3e9d2a59fc99c97d535c8d285d279) | 13 December 2026, 13:41 UTC | 42.45% | 65.12% (build `44057e4`) | 31.15% | 33.22% |
| [`30b93f692a64`](https://github.com/Open-BFME/BFME2-Rebuild/commit/30b93f692a6449bcc3a10e9733d887137aaf3397) | 13 December 2026, 13:05 UTC | 42.44% | 65.12% (build `44057e4`) | 31.15% | 33.22% |
| [`5dc3cd155f87`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5dc3cd155f873b0cdca03a61cf5be34c53814854) | 13 December 2026, 13:03 UTC | 42.44% | 65.12% (build `44057e4`) | 31.15% | 33.22% |
| [`7d66c3adde5d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7d66c3adde5ddaf28bd1ea3a7bff541f33914f9f) | 13 December 2026, 12:50 UTC | 42.43% | 65.12% (build `44057e4`) | 31.14% | 33.22% |
| [`509ae6ad6d85`](https://github.com/Open-BFME/BFME2-Rebuild/commit/509ae6ad6d85ff8bceeec6fbf4fee9ced0e7194a) | 13 December 2026, 12:28 UTC | 42.43% | 65.12% (build `44057e4`) | 31.14% | 33.22% |
| [`da2c788f9f63`](https://github.com/Open-BFME/BFME2-Rebuild/commit/da2c788f9f63c76d8df6f3acdc0ac7a415cc3e4c) | 13 December 2026, 12:22 UTC | 42.43% | 65.12% (build `44057e4`) | 31.14% | 33.22% |
| [`b6cb5a9e6b43`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b6cb5a9e6b430ace4a2793b66e7f2eacc1ef1117) | 13 December 2026, 12:08 UTC | 42.42% | 65.12% (build `44057e4`) | 31.13% | 33.22% |
| [`abface6054d6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/abface6054d65d0102410abb98a51d614db69815) | 13 December 2026, 11:18 UTC | 42.36% | 65.12% (build `44057e4`) | 31.13% | 33.22% |
| [`5336b4cc61b0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5336b4cc61b09fba31ab80f7c80781ee03f19ad0) | 13 December 2026, 09:34 UTC | 42.35% | 65.12% (build `44057e4`) | 31.13% | 33.22% |
| [`550a1d289b44`](https://github.com/Open-BFME/BFME2-Rebuild/commit/550a1d289b44bf0372e252be44933aadc6fb1b43) | 13 December 2026, 08:50 UTC | 42.35% | 65.12% (build `44057e4`) | 31.13% | 33.22% |
| [`7e8ecd138b33`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7e8ecd138b33d197aa59480e2a95d03bb2cc1970) | 13 December 2026, 06:57 UTC | 42.35% | 65.12% (build `44057e4`) | 31.13% | 33.21% |
| [`d72b9550c7dc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d72b9550c7dcc5411b7106fbbdd89d98a2ee9955) | 13 December 2026, 05:37 UTC | 42.35% | 65.01% (build `42ca749`) | 31.13% | 33.21% |
| [`46a5d9558f50`](https://github.com/Open-BFME/BFME2-Rebuild/commit/46a5d9558f50b19d409b59cb4c72be0354f82eee) | 13 December 2026, 05:11 UTC | 42.35% | 65.01% (build `42ca749`) | 31.12% | 33.21% |
| [`2c4615a06f98`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2c4615a06f982096113e0bd23c4e5fb03369621b) | 13 December 2026, 04:54 UTC | 42.35% | 65.01% (build `42ca749`) | 31.12% | 33.21% |
| [`77dda7990dbc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/77dda7990dbc7af944dfb100c80073ab2563f9af) | 12 December 2026, 20:25 UTC | 42.33% | 65.01% (build `42ca749`) | 31.11% | 33.21% |
| [`99a8e8b4c957`](https://github.com/Open-BFME/BFME2-Rebuild/commit/99a8e8b4c9571c77c8f6f34253a57bdbd38e409c) | 12 December 2026, 19:34 UTC | 42.33% | 65.01% (build `42ca749`) | 31.10% | 33.21% |
| [`ae93f792a162`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ae93f792a162f674bd49270fc2fa5b6f27bb9c17) | 12 December 2026, 00:18 UTC | 42.17% | 65.01% (build `42ca749`) | 31.07% | 33.17% |
| [`6a279fb38985`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6a279fb389855c70fe74a4a9ea9929c7385752f4) | 12 December 2026, 00:01 UTC | 42.09% | 65.20% (build `b7ad5f3`) | 31.05% | 33.16% |
| [`7e8871a11e73`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7e8871a11e73e6cb4499a05d903a7f5a405a3842) | 11 December 2026, 23:30 UTC | 42.01% | 65.20% (build `b7ad5f3`) | 30.99% | 33.14% |
| [`9b0c6fa274fb`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9b0c6fa274fb78fe30376c8b8f164834abbc2cd9) | 11 December 2026, 23:12 UTC | 41.99% | 65.20% (build `b7ad5f3`) | 30.98% | 33.13% |
| [`33f6fc9df065`](https://github.com/Open-BFME/BFME2-Rebuild/commit/33f6fc9df0658fb41f3a5f1d5ca37daf2777521e) | 11 December 2026, 22:56 UTC | 41.98% | 65.20% (build `b7ad5f3`) | 30.97% | 33.13% |
| [`957627be47c2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/957627be47c22ae69ed410611c7e430071b692f6) | 11 December 2026, 22:32 UTC | 41.91% | 65.20% (build `b7ad5f3`) | 30.94% | 33.09% |
| [`e842a98b2e68`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e842a98b2e68744522948f22328e619eff369d2d) | 11 December 2026, 21:58 UTC | 41.77% | 65.20% (build `b7ad5f3`) | 30.83% | 33.03% |
| [`32a6a1f5e788`](https://github.com/Open-BFME/BFME2-Rebuild/commit/32a6a1f5e78871c7849625c869eb053990f92229) | 11 December 2026, 21:00 UTC | 41.70% | 65.20% (build `b7ad5f3`) | 30.81% | 33.00% |
| [`fa7cfdac74da`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fa7cfdac74da2a9c04df98fa981f1afaf888167a) | 11 December 2026, 17:28 UTC | 41.29% | 65.20% (build `b7ad5f3`) | 30.66% | 32.92% |
| [`867015df46f8`](https://github.com/Open-BFME/BFME2-Rebuild/commit/867015df46f8ae7e53061135468ee4574bfdd6fc) | 11 December 2026, 16:49 UTC | 41.14% | 65.20% (build `b7ad5f3`) | 30.55% | 32.88% |
| [`2e752ef4fdac`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2e752ef4fdacee1c274fa940af614f10c8e2329e) | 11 December 2026, 15:12 UTC | 40.65% | 65.20% (build `b7ad5f3`) | 30.28% | 32.80% |
| [`2e33550c98ce`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2e33550c98ce4a21f92a1776ca4d11514e4dfa0b) | 11 December 2026, 08:23 UTC | 40.03% | 65.20% (build `b7ad5f3`) | 29.84% | 32.65% |
| [`b7ad5f397fd9`](https://github.com/Open-BFME/BFME2-Rebuild/commit/b7ad5f397fd9ec4d8de3401acadf302a307bce19) | 11 December 2026, 07:53 UTC | 40.03% | 65.18% (build `f37e3db`) | 29.84% | 32.65% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
