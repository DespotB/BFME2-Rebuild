# Nightly build of main 44057e44af: **PARTIAL**

The nightly job compiles every source file, substitutes each file whose functions all match the original into the original program's link, links that image, plays it and compares the game state with the original program's recording, frame by frame.

| Stage | Result |
| --- | --- |
| Compile | success: 3242 of 3242 files compiled, 952 match completely |
| Linking | 8,409 of 12,914 names our written code refers to are provided (65.1%); 4,505 missing, 54 defined twice |
| Whole program | 20,418 of 41,563 functions of the original program are defined (49.1%) |
| Link and play | not live yet: the private game image for this stage is not configured |

Compile shards took 4.5 to 8.6 min; median batch of 8 files 18.8 to 38.4 s across machines.
Wall time 26.3 min; runner minutes by stage {"compile": 188.8}.
