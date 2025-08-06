import glob
import os

directory = os.path.dirname(os.path.abspath(__file__))
file_paths = sorted(glob.glob(f"{directory}/text/*.txt"))

appended_content = []
for file_path in file_paths:
    with open(file_path) as file:
        appended_content.append(file.read().strip())


with open(os.path.join(directory, "output_merged.txt"), 'w') as file:
    file.write("\n".join(appended_content))
