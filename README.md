# Battle for Middle-earth II rebuild: progress

How much of the original game (version 1.06) has been rebuilt as source code that compiles back to the same machine code. Measured automatically after every change; nobody edits this page.

Measured **18 December 2026**. The code figures describe commit [`aea3ee03812f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/aea3ee03812f7e3b7e3df2131db24ded88cd7560) (18 December 2026, 10:09 UTC); the build checks run every day.

![Progress](progress.svg)

## The figures

![The four figures](detail.svg)

**Byte match**: `█████████░░░░░░░░░░░` 44.0% (2,786,789 of 6,333,397 bytes)  
How much of the original game's code, by size, our source code compiles back to byte for byte.

**Linking**: `█████████████░░░░░░░` 66.0% (8,628 of 13,078 names)  
How many of the names the game needs to be assembled into one program our source already provides.
Measured by the daily build of commit [`3152b04b8a96`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3152b04b8a9679b97f2fdffd2c819d184222f321) (17 December 2026), which can be newer or older than the commit the other figures describe.

**Code proven**: `██████░░░░░░░░░░░░░░` 32.0% (2,028,243 of 6,333,397 bytes)  
How much of the code, by size, is byte-matched and also confirmed at every place it refers to other code or data, so the match cannot be a coincidence.

**Finished functions**: `███████░░░░░░░░░░░░░` 33.8% (14,055 of 41,563 functions)  
Functions that are proven, sit in a properly named source file, and belong to a class declared in a final header. Counted in functions, not bytes: small functions are often finished first, so this figure can be ahead of the byte figures.

## Does the rebuilt game run?

Nightly build of commit [`3152b04b8a96`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3152b04b8a9679b97f2fdffd2c819d184222f321) (17 December 2026): Compiles; the game run is not live yet (3,242 of 3,242 source files compile, 1,007 of them match the original completely).

- Starts: not run yet
- Reaches the main menu: not run yet
- Plays a skirmish: not run yet
- Equals the original game: not run yet
- Saves and loads: not run yet

## By part of the game

Byte match, by size, in each part of the source tree, largest part first.

| Part | Byte match | Bar |
| --- | ---: | --- |
| Game engine: GameLogic | 41.5% (630,359 of 1,520,457 bytes) | `████████░░░░░░░░░░░░` |
| Game libraries | 64.6% (707,177 of 1,094,874 bytes) | `█████████████░░░░░░░` |
| Game engine: GameClient | 36.9% (314,330 of 851,114 bytes) | `███████░░░░░░░░░░░░░` |
| Platform layer: W3DDevice | 34.3% (182,459 of 531,547 bytes) | `███████░░░░░░░░░░░░░` |
| Game engine: Common | 52.3% (161,578 of 308,657 bytes) | `██████████░░░░░░░░░░` |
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
| Not yet placed in a named file | 30.7% (405,898 of 1,322,102 bytes) | `██████░░░░░░░░░░░░░░` |
| Not yet assigned to any file | 0.0% (0 of 104,557 bytes) | `░░░░░░░░░░░░░░░░░░░░` |

Provisional class declarations still in use (files under `include/Draft/` that some source file includes): 48. Each should become a final header.

## Clean scoreboard

Byte-matched functions whose name comes from an allowlisted evidence family (`N:ledger`, `X:retail PE exports`, `X:proven`, `S:strong`, `L:vendored=`) and has no placeholder shape, split by proof and by placement. The four cells are disjoint and add up to the total. Descriptive (`D:`) names are left out. Policy version 1, checker `8adf605152d6`.

**Clean matched**: `███████░░░░░░░░░░░░░` 33.4% (2,115,140 of 6,333,397 bytes), 14,902 functions

| Cell | Clean matched |
| --- | ---: |
| Proven, in a named file | 20.2% (1,282,343 of 6,333,397 bytes), 9,616 functions |
| Proven, in `src/unk/` | 4.3% (269,610 of 6,333,397 bytes), 2,453 functions |
| Not yet proven, in a named file | 8.0% (507,016 of 6,333,397 bytes), 2,380 functions |
| Not yet proven, in `src/unk/` | 0.9% (56,171 of 6,333,397 bytes), 453 functions |
| Subtotal proven | 24.5% (1,551,953 of 6,333,397 bytes), 12,069 functions |
| Subtotal not yet proven | 8.9% (563,187 of 6,333,397 bytes), 2,833 functions |

Adjusted for emission forcers: historical (nightly 3152b04b8a96): not applied to this commit (the retained reference-base projection is not complete and bound). Historical is the normal case; the figure above is unadjusted.

Ceiling of the allowlisted, placeholder-free functions: 63.8% (4,043,503 of 6,333,397 bytes), 19,765 functions (62.2% (3,936,397 of 6,333,397 bytes), 19,673 functions in the 3,241 files the state measures).

Since commit `2857c925080d`: 0 functions entered, 0 left, 0 changed proof, 0 changed placement, 0 changed both.

Partial-match drift, in tenths of a percent: 0 lost against the activation snapshot, 0 against each function's best since the last reset. Pull-request holds and refusals: unavailable (only landed commits are measured here).

Functions the original program exports by name: 425 owned by address (35,436 bytes; 266 matched), 419 by their exact name, of 1,964 exports at 1,396 addresses.

Class data members: 0 named from the reviewed table of 22,969 (0.00%; table present), 3,021 still named by their offset, 19,948 with a descriptive name not yet verified.

`include/Draft/` headers: 48 in use as the pull-request check counts them; 46 included directly from outside `include/Draft/`, 2 reached only through other Drafts, 1,858 unused (deferred retirements).

## Over time

![Progress over time](history.svg)

| Commit | Date | Byte match | Linking | Proven | Finished |
| --- | --- | ---: | ---: | ---: | ---: |
| [`aea3ee03812f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/aea3ee03812f7e3b7e3df2131db24ded88cd7560) | 18 December 2026, 10:09 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`2857c925080d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2857c925080de9bc2b4e84a71c86490f9f19c061) | 18 December 2026, 08:28 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`8c3f8131552e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8c3f8131552eafb7ab88ba3f141825284327d9bd) | 18 December 2026, 08:19 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`8ce19a7e2ea5`](https://github.com/Open-BFME/BFME2-Rebuild/commit/8ce19a7e2ea5f76e7d5af2ed05d02d5b09971e56) | 18 December 2026, 07:36 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`cbc68051137f`](https://github.com/Open-BFME/BFME2-Rebuild/commit/cbc68051137f464243ec7e6503b49b065bcb2fa1) | 18 December 2026, 07:18 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`32e75905413e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/32e75905413eb3bbd99c48be15d9937e7c968939) | 18 December 2026, 06:44 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`77510546d89c`](https://github.com/Open-BFME/BFME2-Rebuild/commit/77510546d89cfe134c09a18e91978793db9c3c23) | 18 December 2026, 02:24 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`e82f76d99a41`](https://github.com/Open-BFME/BFME2-Rebuild/commit/e82f76d99a41fcbc9e312dd87929029c593a54e6) | 18 December 2026, 01:54 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`23f26f19d0ca`](https://github.com/Open-BFME/BFME2-Rebuild/commit/23f26f19d0ca6fb1506617ccb8f3df7710bf6432) | 18 December 2026, 01:48 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`83802019ff1b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/83802019ff1be8b2193feda0a307c764ec44a10a) | 18 December 2026, 01:21 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`6452908eb925`](https://github.com/Open-BFME/BFME2-Rebuild/commit/6452908eb925ff8bd97a5622d7ef4f5e5c24ab40) | 18 December 2026, 01:07 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`47bb66a0bf32`](https://github.com/Open-BFME/BFME2-Rebuild/commit/47bb66a0bf32afe8c51db5f86b6a7490d110b249) | 18 December 2026, 01:00 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`67679ce5e60d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/67679ce5e60de1848aceedd87329bb99773e9e91) | 17 December 2026, 22:32 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`c86f8e8e574b`](https://github.com/Open-BFME/BFME2-Rebuild/commit/c86f8e8e574b95f52ef0b34fdcf6f61128eb8d8a) | 17 December 2026, 22:26 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`38e269cf2971`](https://github.com/Open-BFME/BFME2-Rebuild/commit/38e269cf297196d1f089361859b935a2365843f4) | 17 December 2026, 22:12 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`39d952a7f3cf`](https://github.com/Open-BFME/BFME2-Rebuild/commit/39d952a7f3cfc3213ddf039b7da49ee1c2564fab) | 17 December 2026, 22:10 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`7a804f2cf2b6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/7a804f2cf2b6468f9815d9e8ef85e9d474cfb3c9) | 17 December 2026, 21:08 UTC | 44.00% | 65.97% (build `3152b04`) | 32.02% | 33.82% |
| [`713a08a20a85`](https://github.com/Open-BFME/BFME2-Rebuild/commit/713a08a20a85295681bc8a17a88113c6908a972c) | 17 December 2026, 21:07 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`de6dbc691f95`](https://github.com/Open-BFME/BFME2-Rebuild/commit/de6dbc691f95c2e0c0c93093f9f5f12ffea744f7) | 17 December 2026, 20:58 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`68cf7eeb243e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/68cf7eeb243e5a58dda8db22daeb26f203d37674) | 17 December 2026, 20:53 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`3152b04b8a96`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3152b04b8a9679b97f2fdffd2c819d184222f321) | 17 December 2026, 17:50 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`12a96329b518`](https://github.com/Open-BFME/BFME2-Rebuild/commit/12a96329b5181bf57d2fe411ebd58f36b12eb0f5) | 17 December 2026, 15:44 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`a57147a86caf`](https://github.com/Open-BFME/BFME2-Rebuild/commit/a57147a86cafdf9f95d7a031bf916f7bc0bbf442) | 17 December 2026, 15:44 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`3e6eea530584`](https://github.com/Open-BFME/BFME2-Rebuild/commit/3e6eea530584440c7ef69d43cc33cfc193199efe) | 17 December 2026, 14:45 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`5aae2e79f62d`](https://github.com/Open-BFME/BFME2-Rebuild/commit/5aae2e79f62db64dd888799392ed6de9487f3ff0) | 17 December 2026, 14:26 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`2a8237f79866`](https://github.com/Open-BFME/BFME2-Rebuild/commit/2a8237f79866020be4ce269294e15c502f11fc27) | 17 December 2026, 14:25 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`d89e3af8927e`](https://github.com/Open-BFME/BFME2-Rebuild/commit/d89e3af8927ebad8d727945ff02c44c41aa8a210) | 17 December 2026, 14:22 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`24df7c0d5326`](https://github.com/Open-BFME/BFME2-Rebuild/commit/24df7c0d532626bb539e17a11f2c27ffb6066eda) | 17 December 2026, 14:01 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`9b7a66ae8931`](https://github.com/Open-BFME/BFME2-Rebuild/commit/9b7a66ae893159fa25f5469f0dbcc50d6c988570) | 17 December 2026, 13:58 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |
| [`84ab1a91a4b6`](https://github.com/Open-BFME/BFME2-Rebuild/commit/84ab1a91a4b6faeca6aa1efc97c4fa6e3e0263fe) | 17 December 2026, 13:50 UTC | 43.99% | 65.53% (build `4773099`) | 32.02% | 33.82% |

How each figure is computed, with its exact formula: [ci/progress/README.md](https://github.com/Open-BFME/BFME2-Rebuild/blob/main/ci/progress/README.md).
