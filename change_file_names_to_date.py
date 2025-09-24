import os
from pathlib import Path
import datetime
import mimetypes

# Determine the file type (image, video, or unknown) based on its MIME type
def file_type(file):
    mime_type, _ = mimetypes.guess_type(file)  # Guess MIME type from file extension

    if mime_type:
        if mime_type.startswith('image'):
            return("pictures")
        elif mime_type.startswith('video'):
            return("videos")
    else:
        return("Unknown file type")

# Check if the file is an image or a video
def file_is_image_or_video(file):
    type = file_type(file)
    return type == "pictures" or type == "videos"

# Get the earliest timestamp of a file (creation or modification date)
def earliest_date(file):
    ctime = os.path.getctime(file)  # File creation time
    mtime = os.path.getmtime(file)  # File modification time
    return min(ctime, mtime)  # Return the earliest of the two

# Convert a timestamp to a formatted string (e.g., "2023_09_15 14_30_00")
def date_to_string(time_stamp):
    return datetime.datetime.fromtimestamp(time_stamp).strftime("%Y_%m_%d %H_%M_%S")

# Return the earliest file date as a formatted string
def date_created_string(file):
    return date_to_string(earliest_date(file))

# Extract the file extension (e.g., ".jpg")
def file_extension(file):
    name, extension = os.path.splitext(file)
    return extension

# Safely rename a file with a new name while avoiding overwriting existing files
def safe_rename(file, new_name):
    folder = file.parent  # Get the parent folder of the file
    ext = file.suffix     # Keep the original extension
    new_path = folder / (new_name + ext)  # Build the new file path

    counter = 1
    # If a file with the new name already exists, add a counter (e.g., "name(1).jpg")
    while new_path.exists():
        new_path = folder / f"{new_name}({counter}){ext}"
        counter += 1

    file.rename(new_path)  # Rename the file to the new unique path

# Rename all image and video files in a folder based on their earliest date
def rename_files_in_folder(folder_path):
    # Get all files in the folder and subfolders
    files = [f for f in Path(folder_path).rglob('*') if f.is_file()]
    total = len(files)
    print(f"Found {total} files")

    count = 0
    # Loop through each file and process it
    for i, file in enumerate(files, start=1):
        if file_is_image_or_video(file):  # Only rename images and videos
            new_name = date_created_string(file)  # Get date-based name
            safe_rename(file, new_name)  # Rename the file safely
            count += 1

        # Print progress every 100 files to avoid slowing down execution
        if i % 100 == 0:
            print(f"Processed {i}/{total} files")

    print(f"Renamed {count} files")  # Final summary

# Run the script on a specific folder
folder_path = r"E:\Prive\ALLE FOTOS\Rename"
rename_files_in_folder(folder_path)
