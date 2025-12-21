import os
from pathlib import Path
print(Path('spam', 'bacon', 'egg'))

# path to string
print(str(Path('spam', 'bacon', 'eggs')))

# adding file names to the path
from pathlib import Path
myFiles = ['accounts.txt', 'details.csv', 'invite.docx']
for filename in myFiles:
    print(Path(r'C:\Users\Al', filename))

print(Path('spam') / 'bacon' / 'eggs')
print(Path('spam') / Path('bacon', 'eggs'))

print(f"current absolute path is {Path.cwd()}")
# the root directory
print(Path.home())

# Does this path start from the root of the file system
print(Path('/').is_absolute())

p = Path('a')
print(p.resolve())

# make dir
# Path(r'C:\Users\Al\spam').mkdir()

# print out the script owned path
print(Path(__file__).parent)
# from 2nd parameter path to the path in the 1st parameter
print(os.path.relpath('/Users/mmm/Documents/ai/python_in_ai', '/Users/mmm/Documents/C++'))
# go to the parent folder
print(Path.cwd().parents[0])
# go to the grandparent's folder
print(Path.cwd().parents[1])
# go to the parent of grandparent's folder
print(Path.cwd().parents[2])

file_path = '/Applications/Calculator.app/Contents/MacOS/Calculator'
# basename
print(os.path.basename(file_path))  # Calculator
# base directory
print(os.path.dirname(file_path))   # /Applications/Calculator.app/Contents/MacOS
# split the path
print('/usr/bin'.split(os.sep))
# display folders in the current directory
print(os.listdir("/Users/mmm/Documents/python_automation"))
# return the size of the folder entry like a table content
print(os.path.getsize("/Users/mmm/Documents/python_automation"))
# print out the size of the folder
totalSize = 0
folder = "/Users/mmm/Documents/python_automation"
for filename in os.listdir(folder):
    filepath = os.path.join(folder, filename)
    totalSize += os.path.getsize(filepath)
print(totalSize)

# glob displays folder content
# get all the files with PosixPath
p60 = Path("/Users/mmm/Documents/python_automation")
print(list(p60.glob("*")))
# get all the files ends with txt
print(list(p.glob('*.txt')))
# ? match one character
list(p.glob('project?.docx'))

# get all the .txt file inside this folder
# older way
# os.listdir('C:/Windows/System32')
p = Path("/Users/mmm/Documents/python_automation")
for textFilePathObj in p.glob('*.txt'):
    print(textFilePathObj)

# file.exists()
# file.is_file()
# file.is_dir()
# print(Path('D:/').exists())