# Nightly build of main 8f89b4aaf7: **PARTIAL**

The nightly job compiles every source file, substitutes each file whose functions all match the original into the original program's link, links that image, plays it and compares the game state with the original program's recording, frame by frame.

| Stage | Result |
| --- | --- |
| Compile | success: 3242 of 3242 files compiled, 988 match completely |
| Linking | 8,455 of 12,972 names our written code refers to are provided (65.2%); 4,517 missing, 38 defined twice |
| Static providers | 7,203 of 12,972 names have direct candidates with consistent metadata. 21 have conflicting definitions and 8 are ambiguous. 39 have multiple candidates. Actual linker selection remains untested here. |
| Whole program | 20,524 of 41,563 functions of the original program are defined (49.4%) |
| Hybrid link (public inputs) | image linked: 813 of 988 matching files substituted (9106 functions), 0 unresolved, 0 duplicate names, 0 blocking size findings |
| Link and play | not live yet: the private game image for this stage is not configured |

Compile shards took 2.5 to 10.5 min; median batch of 8 files 11.2 to 42.8 s across machines.
Wall time 40.1 min; runner minutes by stage {"compile": 170.3, "publish": 0.0, "hybrid_link": 15.6}.
