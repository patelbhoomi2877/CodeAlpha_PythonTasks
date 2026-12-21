import os
import shutil

source = input("Source folder path: ")
dest = os.path.join(source, "jpg_images")
os.makedirs(dest, exist_ok=True)

count = 0
for file in os.listdir(source):
    if file.lower().endswith(".jpg"):
        shutil.move(os.path.join(source, file), os.path.join(dest, file))
        count += 1

print(f"{count} jpg files moved to {dest}")