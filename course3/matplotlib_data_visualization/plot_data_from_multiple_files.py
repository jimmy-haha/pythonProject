import matplotlib.pyplot as plt
import glob

file_paths = sorted(glob.glob("files/*.txt"))

name_value_dic = {}

for file_path in file_paths:
    with open(file_path) as file:
        name_value_dic[file_path[-5]] = float(file.read().strip())

plt.figure(figsize=(10, 6))
plt.title('data from text multiple files')
plt.plot(name_value_dic.keys(), name_value_dic.values(), marker='o', linestyle='-', color='g')
plt.xlabel('File Name')
plt.ylabel('Number')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
