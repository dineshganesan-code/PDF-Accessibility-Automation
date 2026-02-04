import os

main_path = r"D:\Dinesh_Ganesan\2024\Accessibility_Regression\Master_Files"

folders = []

for item in os.listdir(main_path):
    full_path = os.path.join(main_path, item)

    if os.path.isdir(full_path):
        folders.append(item)

print(folders)