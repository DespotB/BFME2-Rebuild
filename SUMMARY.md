# Nightly build of main 2d6945d38f: **FAIL**

The nightly job compiles every source file, substitutes each file whose functions all match the original into the original program's link, links that image, plays it and compares the game state with the original program's recording, frame by frame.

| Stage | Result |
| --- | --- |
| Compile | failure: 3142 of 3142 files compiled, 963 match completely |
| Linking | not measured this run |
| Linking shown | 8,537 of 13,041 from the earlier run of 2026-12-15 (commit 21d0c95e40); the newest run did not measure it |
| Hybrid link (public inputs) | not measured this run: expected 32 compile shards to link; found 31 |
| Link and play | not live yet: the private game image for this stage is not configured |

Compile shards took 2.3 to 5.5 min; median batch of 8 files 10.5 to 24.8 s across machines.
Wall time 19.8 min; runner minutes by stage {"compile": 139.8, "publish": 0.0, "hybrid_link": 0.2}.
