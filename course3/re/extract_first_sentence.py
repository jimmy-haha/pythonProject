import os
import re

directory = "directory"
file_names = os.listdir(directory)

lines = []
for file_name in file_names:
    file_path = os.path.join(directory, file_name)
    with open(file_path, 'r') as file:
        read = file.read()
        pattern = r'[A-Za-z0-9,;"\'\s\-()]+[.!?]'
        lines.append(re.findall(pattern, read)[0])


for line in lines:
    print(line)
