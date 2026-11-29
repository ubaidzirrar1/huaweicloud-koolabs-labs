# Lab 3 (2031) - Goods Recognition - Task 2
# Recreated from the lab steps. This code ran in the ModelArts notebook.
# It downloads the lab project package, opens it, and copies the
# project folder to the OBS bucket.

import moxing as mox

# 1. The project package Superstore_Recognition.tar.gz is downloaded
#    in the notebook from the lab link, and then extracted.
#    After extraction we have a folder: Superstore_Recognition
#    Inside it: model/ and data/

# 2. Copy the project folder to the OBS bucket
mox.file.copy_parallel(
    'Superstore_Recognition',
    'obs://superecognition-9965/Superstore_Recognition'
)

print("Project copied to obs://superecognition-9965/Superstore_Recognition")
