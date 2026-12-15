# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **15 December 2026**. The code figures describe commit [`ca85c01365a0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ca85c01365a05381b560a0267baba153f483e55a) (15 December 2026, 11:53 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 43.7% (2,765,408 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 65.2% (8,455 of 12,972 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`8f89b4aaf783`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8f89b4aaf783184479bdc05fae26eba6ba3282e6) (14 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 31.8% (2,011,635 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.6% (13,958 of 41,563 functions)  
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
| Game engine: GameLogic | 40.9% (621,864 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.5% (706,610 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.5% (310,653 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.1% (181,503 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.4% (401,854 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`ca85c01365a0`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ca85c01365a05381b560a0267baba153f483e55a) | 15 December 2026, 11:53 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.76% | 33.58% |
| [`5252ef1ef282`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5252ef1ef2826136fe17e5527de75003d46dfccb) | 15 December 2026, 11:46 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.76% | 33.58% |
| [`e56d8f52c584`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e56d8f52c584ff08639722198b304144deb52a7e) | 15 December 2026, 11:28 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.76% | 33.58% |
| [`10f4537b7394`](https://github.com/Open-BFME/BFME2-Rebuild/commit/10f4537b7394996a8316ac352932339125e6444e) | 15 December 2026, 11:10 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.76% | 33.58% |
| [`c00c64ba69fd`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c00c64ba69fdf2f7dc2ab7592e18f773f78f1928) | 15 December 2026, 10:14 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.76% | 33.58% |
| [`c926781fe48d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c926781fe48dc44aadd08766142295dcf56a091d) | 15 December 2026, 09:55 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.75% | 33.58% |
| [`3cf269b0f378`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3cf269b0f3783a53977119ada24412ebfb2ad43a) | 15 December 2026, 09:51 UTC | 43.66% | 65.18% (build `8f89b4a`) | 31.75% | 33.58% |
| [`772d80700402`](https://github.com/Open-BFME/BFME2-Rebuild/commit/772d807004025049839b13bd3e110e983b8819ee) | 15 December 2026, 09:26 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.57% |
| [`731ce7fb2f45`](https://github.com/Open-BFME/BFME2-Rebuild/commit/731ce7fb2f455bdf7ec78c908115612136b30cdc) | 15 December 2026, 09:13 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.57% |
| [`3df3d862f33a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3df3d862f33a0bc67aaf71b5323c7f12541572ee) | 15 December 2026, 09:05 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.57% |
| [`d2d1df80aa2a`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d2d1df80aa2ad7eeef9e6094371dca4e551a7ae8) | 15 December 2026, 08:59 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.57% |
| [`92b3b11b8e5d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/92b3b11b8e5d55beb2eaddf85eb9ed4ef4e64ffd) | 15 December 2026, 08:53 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.57% |
| [`1495a009aef7`](https://github.com/Open-BFME/BFME2-Rebuild/commit/1495a009aef7c4ce632d8533e6e11e1a695ce2dc) | 15 December 2026, 08:22 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`31cbca3e308d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/31cbca3e308ddce826cfd561d2afbbbddab01061) | 15 December 2026, 08:05 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`9743def1f2de`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9743def1f2de853b6c2f247515a923640ffae10a) | 15 December 2026, 05:44 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`0cba22d7cdb4`](https://github.com/Open-BFME/BFME2-Rebuild/commit/0cba22d7cdb4a6514f7ef3a499497a556e07c2f2) | 15 December 2026, 05:33 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`a91aa61dfd02`](https://github.com/Open-BFME/BFME2-Rebuild/commit/a91aa61dfd0201bae132ddf647b745d3f5609510) | 14 December 2026, 21:26 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`9106e81b1f99`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9106e81b1f9993d7ceb660893d0f5890dc1dfb9b) | 14 December 2026, 20:41 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`9395799514fb`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9395799514fb106eb4b35d733f00a935b2dc90d6) | 14 December 2026, 17:33 UTC | 43.65% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`2785172def60`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2785172def60189b4aed6e9e0ef36d0e6596dac8) | 14 December 2026, 16:53 UTC | 43.64% | 65.18% (build `8f89b4a`) | 31.75% | 33.56% |
| [`6d822ae7469c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6d822ae7469cf05c9c3635f33031942791cd16d3) | 14 December 2026, 16:36 UTC | 43.63% | 65.18% (build `8f89b4a`) | 31.74% | 33.55% |
| [`a1a5ab09c4e1`](https://github.com/Open-BFME/BFME2-Rebuild/commit/a1a5ab09c4e15bbaaaf401b991b1629d0768d7af) | 14 December 2026, 16:23 UTC | 43.60% | 65.18% (build `8f89b4a`) | 31.67% | 33.53% |
| [`cdf1cd255c9f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/cdf1cd255c9f653adec371aea6cb2e167f593be3) | 14 December 2026, 15:38 UTC | 43.58% | 65.18% (build `8f89b4a`) | 31.65% | 33.52% |
| [`c14fe4a1e490`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c14fe4a1e490d296cf95b0575817b756d0bc997f) | 14 December 2026, 14:33 UTC | 43.58% | 65.18% (build `8f89b4a`) | 31.65% | 33.52% |
| [`59aeb9ae196f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/59aeb9ae196fcfe374b74e3f37eda53d5a1ddefb) | 14 December 2026, 13:11 UTC | 43.51% | 65.18% (build `8f89b4a`) | 31.61% | 33.49% |
| [`9d269900290e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9d269900290ed42d39e1c94dfd6bff998ed9e8c5) | 14 December 2026, 12:42 UTC | 43.48% | 65.18% (build `8f89b4a`) | 31.61% | 33.49% |
| [`ebe3e9430ae3`](https://github.com/Open-BFME/BFME2-Rebuild/commit/ebe3e9430ae388f41d02391bded36c3170fae1b0) | 14 December 2026, 12:02 UTC | 43.44% | 65.18% (build `8f89b4a`) | 31.60% | 33.47% |
| [`6e623a9a7a09`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6e623a9a7a09c18470631b2ec79207d886a603a8) | 14 December 2026, 10:48 UTC | 43.44% | 65.18% (build `8f89b4a`) | 31.60% | 33.47% |
| [`515a3f8ac0c2`](https://github.com/Open-BFME/BFME2-Rebuild/commit/515a3f8ac0c2e0d7fc1cdc900167bd78760a7992) | 14 December 2026, 10:24 UTC | 43.32% | 65.18% (build `8f89b4a`) | 31.51% | 33.41% |
| [`5587a0c37506`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5587a0c37506f6692a46f7e3fdadd5f9cdf89a1d) | 14 December 2026, 09:57 UTC | 43.32% | 65.18% (build `8f89b4a`) | 31.51% | 33.41% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
