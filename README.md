# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **15 December 2026**. The code figures describe commit [`c5caa6cd162f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c5caa6cd162f79589a2b32ee9aa2ffaf16b35851) (15 December 2026, 19:09 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 43.7% (2,769,598 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.5% (8,537 of 13,041 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`21d0c95e4013`](https://github.com/Open-BFME/BFME2-Rebuild/commit/21d0c95e401303e48a6d9a21149b7c938f77027f) (15 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.8% (2,015,059 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.7% (13,986 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`21d0c95e4013`](https://github.com/Open-BFME/BFME2-Rebuild/commit/21d0c95e401303e48a6d9a21149b7c938f77027f) (15 December 2026): Compiles; the game run is not live yet (3,242 of 3,242 source files compile, 991 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 41.0% (623,802 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.5% (706,658 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.5% (310,965 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.2% (181,605 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.0% (160,498 of 308,657 bytes) | `██████████░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.5% (403,644 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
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
| [`6b1f17314dfa`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6b1f17314dfa481db7d84184c1327a953a2373f5) | 15 December 2026, 17:30 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.80% | 33.62% |
| [`8cb572f67f8d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8cb572f67f8dc6810efbc1d1c3fe064377597d0e) | 15 December 2026, 17:23 UTC | 43.72% | 65.46% (build `21d0c95`) | 31.80% | 33.62% |
| [`f8ff5d675674`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f8ff5d675674b96af5c942f30a8d7db301e61c94) | 15 December 2026, 17:20 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.80% | 33.62% |
| [`30f910f9400d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/30f910f9400d34b584346e9d94d7eb1d27ad5458) | 15 December 2026, 17:19 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.80% | 33.61% |
| [`f34cf1909699`](https://github.com/Open-BFME/BFME2-Rebuild/commit/f34cf1909699b324d9f5b244472a98ba27a5b8ee) | 15 December 2026, 17:08 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.80% | 33.61% |
| [`0e30f2930a1d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0e30f2930a1d9e6039bb7d4ad41fcaada587874c) | 15 December 2026, 17:04 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.80% | 33.61% |
| [`90383f7babdc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/90383f7babdc5e40c3745868c05389a2a80a95b1) | 15 December 2026, 16:45 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.80% | 33.61% |
| [`45aeeccddbcc`](https://github.com/Open-BFME/BFME2-Rebuild/commit/45aeeccddbcca6e32ca635affe2ce3cce1ec5e8b) | 15 December 2026, 16:28 UTC | 43.71% | 65.46% (build `21d0c95`) | 31.79% | 33.60% |
| [`56f8e76f2152`](https://github.com/Open-BFME/BFME2-Rebuild/commit/56f8e76f2152a497947af51aa6a555c089671f27) | 15 December 2026, 16:27 UTC | 43.70% | 65.46% (build `21d0c95`) | 31.79% | 33.60% |
| [`d8805a039b34`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d8805a039b34a7917295dd57b5e1ac6d2a073d4a) | 15 December 2026, 16:05 UTC | 43.70% | 65.46% (build `21d0c95`) | 31.79% | 33.60% |
| [`382fac85ff91`](https://github.com/Open-BFME/BFME2-Rebuild/commit/382fac85ff9149db20e973e0655d78de9c744685) | 15 December 2026, 16:02 UTC | 43.70% | 65.46% (build `21d0c95`) | 31.78% | 33.60% |
| [`26291af9a088`](https://github.com/Open-BFME/BFME2-Rebuild/commit/26291af9a08856be83a8b03e4db4726bf7f69a6a) | 15 December 2026, 15:34 UTC | 43.69% | 65.46% (build `21d0c95`) | 31.78% | 33.60% |
| [`bb87fde8ead2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/bb87fde8ead209f911a0ccad0ab6ac7a8ac8c18f) | 15 December 2026, 15:21 UTC | 43.69% | 65.46% (build `21d0c95`) | 31.78% | 33.60% |
| [`6459a5380298`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6459a538029836901f8373f4a658aaa2fe4e8f96) | 15 December 2026, 15:20 UTC | 43.69% | 65.46% (build `21d0c95`) | 31.78% | 33.60% |
| [`606be38d9d5c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/606be38d9d5c0a9f6d9f8cbbe8889563150ec5f6) | 15 December 2026, 14:48 UTC | 43.69% | 65.46% (build `21d0c95`) | 31.78% | 33.59% |
| [`fa1cd7d77860`](https://github.com/Open-BFME/BFME2-Rebuild/commit/fa1cd7d778609346f49e6f9ebf679c0ccc575ff4) | 15 December 2026, 14:44 UTC | 43.69% | 65.46% (build `21d0c95`) | 31.78% | 33.59% |
| [`64f24c204e3c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/64f24c204e3cae8d31a337cd47588033dbfb3a0e) | 15 December 2026, 14:02 UTC | 43.68% | 65.46% (build `21d0c95`) | 31.78% | 33.59% |
| [`76c090f00427`](https://github.com/Open-BFME/BFME2-Rebuild/commit/76c090f0042716c3c5e386888b563e6b0a428a11) | 15 December 2026, 14:02 UTC | 43.68% | 65.46% (build `21d0c95`) | 31.78% | 33.59% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
