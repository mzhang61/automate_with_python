"""
==================== shutil / os / glob CHEAT SHEET ====================

shutil = shell utilities
Used for copying, moving, renaming, and deleting files and folders.
⚠️ These operations affect the real file system. Be careful.

-------------------- COPYING --------------------

shutil.copy(src, dst)
- Copies a single file
- If dst is a folder -> keeps original filename
- If dst is a file path -> copies and renames
- Creates file if not exists, overwrites if exists

shutil.copytree(src_dir, dst_dir)
- Copies an entire directory (including subfolders and files)
- dst_dir MUST NOT exist, otherwise raises an error

-------------------- MOVING / RENAMING --------------------

shutil.move(src, dst)
- If dst is an existing folder -> moves src into it
- If dst is a filename -> moves and renames src
- If dst folder does NOT exist -> ⚠️ may rename file accidentally
- Parent directories of dst must exist

-------------------- DELETING (DANGEROUS) --------------------

os.unlink(path)
- Deletes a single file (permanent)

os.rmdir(path)
- Deletes an empty folder only

shutil.rmtree(path)
- Deletes a folder and EVERYTHING inside it (nuclear option)

⚠️ Always PRINT paths before deleting!

-------------------- glob (FILE MATCHING) --------------------

glob = pattern-based file searching
Path.glob() returns Path objects

Common patterns:
*        matches any characters (0 or more)
?        matches exactly 1 character
+        matches 1 or more
**/*     recursive match (all subfolders)

Examples:
Path('.').glob('*.py')        # all .py files in current directory
Path.home().glob('*.txt')    # all txt files in home directory
Path('.').glob('**/*.log')   # all log files recursively

-------------------- SAFE DELETE TEMPLATE --------------------

for f in Path.home().glob('*.log'):
    print(f)          # dry run (check first)
    # os.unlink(f)    # uncomment only after confirming

=======================================================================
"""

"""
==================== SAFE DELETE & DIRECTORY WALKING ====================

send2trash
-----------
send2trash.send2trash(path)
- Sends files/folders to the system trash (Recycle Bin / Trash)
- Safer than os.unlink() or shutil.rmtree()
- Files can be restored later
- Does NOT free disk space
- Cannot restore files from trash

Use send2trash for normal scripts.
Use os/shutil delete only when disk space must be freed.

------------------------------------------------

os.walk()
---------
Used to walk (traverse) a directory tree recursively.

Syntax:
for folderName, subfolders, filenames in os.walk(path):

Returned values per iteration:
- folderName : current directory path (string)
- subfolders : list of subdirectory names
- filenames  : list of filenames in current directory

Notes:
- Does NOT change current working directory
- Traverses top-down by default
- Useful for batch operations (rename, delete, scan)

------------------------------------------------

Safe delete pattern (recommended):

import send2trash
import os

for folder, subs, files in os.walk('target_folder'):
    for f in files:
        path = os.path.join(folder, f)
        print(path)                 # dry run
        # send2trash.send2trash(path)

------------------------------------------------

Permanent delete (dangerous):

os.unlink(file)        # delete file
os.rmdir(folder)       # delete empty folder
shutil.rmtree(folder)  # delete folder + all contents

ALWAYS print paths before deleting!

=======================================================================
"""