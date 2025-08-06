import os
import shutil

directory = "Downloads"

for root, dirs, files in os.walk(directory):
    # remove files
    for file in files:
        os.remove(os.path.join(root, file))
    
    # remove directory
    for dire in dirs:
        shutil.rmtree(os.path.join(root, dire))
