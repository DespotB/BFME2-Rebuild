# Nightly build of main 21d0c95e40: **PARTIAL**

The nightly job compiles every source file, substitutes each file whose functions all match the original into the original program's link, links that image, plays it and compares the game state with the original program's recording, frame by frame.

| Stage | Result |
| --- | --- |
| Compile | success: 3242 of 3242 files compiled, 991 match completely |
| Linking | 8,537 of 13,041 names our written code refers to are provided (65.5%); 4,504 missing, 40 defined twice |
| Static providers | 7,283 of 13,041 names have direct candidates with consistent metadata. 22 have conflicting definitions and 8 are ambiguous. 40 have multiple candidates. Actual linker selection remains untested here. |
| Whole program | 20,608 of 41,563 functions of the original program are defined (49.6%) |
| Hybrid link (public inputs) | image linked: 815 of 991 matching files substituted (9108 functions), 0 unresolved, 0 duplicate names, 0 blocking size findings |
| Link and play | not live yet: the private game image for this stage is not configured |

Compile shards took 2.6 to 7.9 min; median batch of 8 files 11.6 to 33.0 s across machines.
Wall time 35.0 min; runner minutes by stage {"compile": 157.3, "hybrid_link": 12.5}.
