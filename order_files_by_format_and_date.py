import os
from pathlib import Path
import shutil
import mimetypes

# Collect all files in the folder (recursively) and return their paths
def list_all_files(folder_path):
    result = []  # Store collected file paths
    count = 0
    files = list(Path(folder_path).rglob('*'))  # Find all files/folders
    number_of_files = sum(1 for f in files if f.is_file())  # Count total files

    last_printed = -1  # Keep track of last printed percentage
    
    for file in files:
        if file.is_file():
            # Skip files that are already in the "ordered" folder
            if "ordered" in str(file.relative_to(folder_path).parts):
                continue
            result.append(str(file))  # Store file path as string
            count += 1
            # Print progress in percentage while gathering files
            last_printed = print_percentage("gathering files", count, number_of_files, last_printed)

    return result

# Get the file extension (e.g., ".jpg")
def file_extension(file):
    name, extension = os.path.splitext(file)
    return extension

# Get the file extension without the dot (e.g., "jpg")
def file_extension_name(file):
    return file_extension(file)[1:]

# Determine file type (pictures, videos, or unknown) using MIME type
def file_type(file):
    mime_type, _ = mimetypes.guess_type(file)

    if mime_type:
        if mime_type.startswith('image'):
            return("pictures")
        elif mime_type.startswith('video'):
            return("videos")
    else:
        return("Unknown file type")

# Check if a file is either an image or a video
def file_is_image_or_video(file):
    type = file_type(file)
    return type == "pictures" or type == "videos"

# Get the file name (without path)
def file_name(file):
    return Path(file).name

# Extract file type, year, and month from the file name
# (Assumes file names start with a date format like "YYYY_MM_DD...")
def extension_year_month(file):
    if file_is_image_or_video(file):
        type = file_type(file)
        name = file_name(file)
        year = name[0:4]   # Characters 0–3 = year
        month = name[5:7]  # Characters 5–6 = month
        return type, year, month

# Create a nested dictionary structure {type -> year -> month -> [files]}
def create_dictionary(all_files):
    file_dict = {}

    for file in all_files:
        if file_is_image_or_video(file):
            ext, year, month = extension_year_month(file)
        else:
            # Put all non-image/video files into a separate group
            ext, year, month = "other_files", "00", "00"

        # Ensure the dictionary has the correct nested structure
        if ext not in file_dict:
            file_dict[ext] = {}
        if year not in file_dict[ext]:
            file_dict[ext][year] = {}
        if month not in file_dict[ext][year]:
            file_dict[ext][year][month] = []

        # Add the file to the correct folder group
        file_dict[ext][year][month].append(file)
    
    return file_dict

# Move files into folders based on type/year/month dictionary
def move_files(file_dict, folder_path, all_files_count):
    ordered_folder = Path(folder_path) / "ordered"
    ordered_folder.mkdir(exist_ok=True)  # Create root "ordered" folder if needed

    count = 0
    last_printed = -1
    skipped_files = []  # Keep track of files that failed to move

    # Walk through the dictionary structure
    for ext, years in file_dict.items():
        for year, months in years.items():
            for month, files in months.items():
                # Build target folder (e.g., ordered/pictures/2023/09)
                target_folder = ordered_folder / ext / year / month
                target_folder.mkdir(parents=True, exist_ok=True)
                
                for file in files:
                    target_file = target_folder / Path(file).name
                    try:
                        # Move file to its new location
                        shutil.move(file, target_file)
                    
                    except (PermissionError, OSError) as e:
                        # Skip files with permission issues
                        print(f"Skipped file due to permission error: {file}")
                        skipped_files.append(file)
                        continue

                    count += 1
                    # Print percentage progress while moving files
                    last_printed = print_percentage("moving files", count, all_files_count, last_printed)

    # Print a summary of files that could not be moved
    if skipped_files:
        print("\nSummary of skipped files:")
        for f in skipped_files:
            print(f)

# Print percentage progress for long-running loops
def print_percentage(part, count, total, last_printed):
    percent = int((count / total) * 100)
    if percent >= last_printed + 1:  # Only print if we passed the next percentage point
        print(f"{part}: {percent}% completed")
        return percent
    return last_printed


# ----------------------
# Main script execution
# ----------------------

# Path to the folder containing files
folder_path = r"E:\Prive\ALLE FOTOS\Order"

# Gather all files
all_files = list_all_files(folder_path)
all_files_count = len(all_files)

print(f"{all_files_count} files found")

# Organize files into a dictionary by type/year/month
file_dict = create_dictionary(all_files)

# Move files into ordered folders
move_files(file_dict, folder_path, all_files_count)

print(f"{all_files_count} files processed")
