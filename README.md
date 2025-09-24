Photo & Video File Organizer
============================

This project contains three Python scripts designed to help clean up and organize a large collection of photo and video files. The scripts should be run in sequence to ensure duplicates are removed, filenames are standardized, and files are organized into folders by type and date.

------------------------------------------------------------
Scripts Overview
------------------------------------------------------------

1. remove_duplicates_from_folder.py
-----------------------------------
Purpose:
- Scans through a folder (including all subfolders) to detect and remove duplicate files.
- Duplicates are identified by file size and then verified by a deep content comparison.

Main steps:
1. Recursively list all files.
2. Compare files by size, then by byte-to-byte comparison.
3. Remove duplicates, keeping only one copy of each file.

Default folder path:
folder_path = r"E:\Prive\ALLE FOTOS" should be changed to your own folder


2. change_file_names_to_date.py
--------------------------------
Purpose:
- Renames all photos and videos in the folder based on their earliest available date (creation or modification time).
- Ensures files are renamed in the format:
  YYYY_MM_DD HH_MM_SS.ext
- If multiple files share the same timestamp, a counter is appended (e.g., (1), (2)).

Main steps:
1. Detect whether a file is an image or video.
2. Get the earliest timestamp of each file.
3. Rename the file with a date-based format, ensuring uniqueness.

Default folder path:
folder_path = r"E:\Prive\ALLE FOTOS\Rename" should be changed to a new folder


3. order_files_by_format_and_date.py
-------------------------------------
Purpose:
- Sorts all files into an ordered folder structure based on file type and timestamp.
- Images and videos are placed into subfolders by:
  ordered/<type>/<year>/<month>/
  Example:
  ordered/pictures/2023/09/
  ordered/videos/2021/12/
- Non-image/video files are placed in:
  ordered/other_files/00/00/

Main steps:
1. Collect all files in the folder recursively.
2. Parse filenames (which now start with YYYY_MM_DD) to extract year and month.
3. Move files into corresponding folders by type/year/month.

Default folder path:
folder_path = r"E:\Prive\ALLE FOTOS\Order"


------------------------------------------------------------
How to Run
------------------------------------------------------------
1. Place your files into the input folder defined in each script.
2. Run the scripts in the following order:

   python remove_duplicates_from_folder.py
   python change_file_names_to_date.py
   python order_files_by_format_and_date.py

3. After running all three scripts:
   - All duplicates will be removed.
   - Files will be renamed with their creation date.
   - Files will be neatly sorted into subfolders under "ordered/".


------------------------------------------------------------
Requirements
------------------------------------------------------------
- Python 3.x
- Standard libraries only (no external dependencies):
  os, pathlib, filecmp, shutil, mimetypes, datetime


------------------------------------------------------------
Notes
------------------------------------------------------------
- Default folder paths (folder_path) are hardcoded inside each script. Update them as needed for your file system.
- Make sure you back up your files before running the scripts, since duplicates are permanently deleted.
- Progress updates are printed to the console for large collections.

