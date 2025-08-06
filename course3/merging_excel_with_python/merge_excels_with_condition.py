import os
import pandas as pd

directory = "excels"

file_names = os.listdir(directory)
file_paths = [os.path.join(directory, file_name) for file_name in file_names]

# group_2025 = [file_path for file_path in file_paths if '2025' in file_path]
# group_2024 = [file_path for file_path in file_paths if '2024' in file_path]

groups = {}
for file_path in file_paths:
    key = file_path[-9:-5]
    if key not in groups:
        groups[key] = [file_path]
    else:
        groups.get(key).append(file_path)

for key, paths in groups.items():
    dfs = [pd.read_excel(path) for path in paths]
    merged_df = pd.concat(dfs, ignore_index=True)
    merged_df.to_excel(f"{directory}/merged_{key}.xlsx", index=False)
