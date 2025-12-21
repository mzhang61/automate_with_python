"""
==================== zipfile MODULE CHEAT SHEET ====================

zipfile module
--------------
Used to read, extract, and create ZIP archive files.
A ZIP file can contain multiple files and folders, often compressed.

------------------------------------------------
READING ZIP FILES
------------------------------------------------

import zipfile
from pathlib import Path

p = Path.home()
/ in path object means concatenation
zipObj = zipfile.ZipFile(p / 'example.zip')

zipObj.namelist()
- Returns a list of file/folder names inside the ZIP
- Folder names end with '/'

zipObj.getinfo(name)
- Returns a ZipInfo object for a specific file
- name must match exactly an entry from namelist()

ZipInfo attributes:
- file_size      -> original size (bytes)
- compress_size  -> compressed size (bytes)

Example:
info = zipObj.getinfo('spam.txt')
compression_ratio = info.file_size / info.compress_size

Always close ZIP file when done:
zipObj.close()

------------------------------------------------
EXTRACTING ZIP FILES
------------------------------------------------

zipObj.extractall()
- Extracts ALL contents into current working directory

zipObj.extractall('target_folder')
- Extracts ALL contents into target_folder
- Folder is created if it does not exist

zipObj.extract(name)
- Extracts a SINGLE file to current directory
- Returns absolute path of extracted file

zipObj.extract(name, 'target_folder')
- Extracts a SINGLE file to target_folder
- Folder is created if it does not exist

IMPORTANT:
- File names passed to extract() MUST match namelist() exactly
- ZIP paths use forward slashes '/'

------------------------------------------------
BASIC SAFETY NOTES
------------------------------------------------

- ZIP files may contain many files and folders
- Always check namelist() before extracting
- Close the ZipFile object after use
 # >>> exampleZip.extract('spam.txt')
'C:\\spam.txt'
 # >>> exampleZip.extract('spam.txt', 'C:\\some\\new\\folders')
 # 'C:\\some\\new\\folders\\spam.txt'
 # >>> exampleZip.close()
===================================================================
"""
"""
==================== ZIPFILE PROJECT SUMMARY ====================

zipfile.ZipFile(path, mode)
- 'w' : write (overwrite ZIP)
- 'a' : append (add files)
- 'r' : read

zipObj.write(file, ZIP_DEFLATED)
- Compress and add file to ZIP

------------------------------------------------
RENAMING FILES WITH REGEX
------------------------------------------------
1. Use regex to find date in filename
2. Extract parts using groups
3. Rebuild filename
4. Rename using shutil.move()
5. Always print first (dry run)

------------------------------------------------
BACKUP FOLDER TO ZIP
------------------------------------------------
1. Find unused ZIP name (folder_N.zip)
2. Create ZIP in write mode
3. Walk directory tree with os.walk()
4. Add folders and files
5. Skip old backup ZIPs

------------------------------------------------
IMPORTANT RULES
------------------------------------------------
- ZIP write mode overwrites existing ZIP
- Always test with print() before rename/move
- Close ZipFile objects after use

================================================
"""