from pathlib import Path

p = Path('spam.txt')
print(p.write_text('Hello, World!'))
print(p.read_text())

f = open('file.txt', 'w+')
f.write('Hello, World!\n Hello, World!\n Hello, World!\n')
f.seek(0)                    # move cursor back to start
print(f.readlines())
f.close()

baconFile = open('bacon.txt', 'w+')
baconFile.write("hello, ni hao,\n nihao,\n")
baconFile.seek(0)
content = baconFile.read()
baconFile.close()
print(content)

