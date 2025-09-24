import os
from pathlib import Path
import filecmp

# Function to recursively list all files in a given folder path
def list_all_files(folder_path):
    return [str(file) for file in Path(folder_path).rglob('*') if file.is_file()]

# Function to check if two files have the same size (fast pre-check before deeper comparison)
def files_same_size(file1, file2):
    stat1 = os.stat(file1)
    stat2 = os.stat(file2)

    return stat1.st_size == stat2.st_size

# Function to check if two files are identical
# First checks size (cheap), then compares file content byte by byte (expensive)
def files_are_identical(file1, file2):
    if not files_same_size(file1, file2):
        return False 
    return filecmp.cmp(file1, file2, shallow=False)

# Function to find duplicate files in a folder
def find_duplicates(folder_path):
    all_files = list_all_files(folder_path)  # Get all files
    checked = set()                          # Keep track of already compared files
    duplicates = []                          # Store duplicates found

    # Compare each file with all others that come after it in the list
    for i, file1 in enumerate(all_files):
        if file1 in checked:
            continue
        group = []
        for j in range(i + 1, len(all_files)):
            file2 = all_files[j]
            # Only check unprocessed files, and if identical -> mark as duplicate
            if file2 not in checked and files_are_identical(file1, file2):
                group.append(file2)
                checked.add(file2)
        if group:
            # Add all duplicates of file1 (excluding file1 itself)
            duplicates.extend(group)
    return duplicates

# Function to remove all duplicates from the folder
def remove_duplicates(folder_path):
    removed = 0
    for duplicate in find_duplicates(folder_path):
        os.remove(duplicate)  # Delete duplicate file
        removed += 1
    return f"total files removed - {removed}"

# Specify folder path
folder_path = r"E:\Prive\ALLE FOTOS"

# Find and remove all duplicate files
print(remove_duplicates(folder_path))
