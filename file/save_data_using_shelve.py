import shelve
import pprint

with shelve.open('mydata') as shelfFile:
    cats = ['Zophine', 'Pooka', 'Simon']
    shelfFile['cats'] = cats

with shelve.open('mydata') as shelfFile:
    print(shelfFile['cats'])

with shelve.open('mydata') as shelfFile:
    print(list(shelfFile.keys()))
    print(list(shelfFile.values()))

# inspect_mydata
with shelve.open('mydata') as db:
    print("All keys in mydata:")
    print(list(db.keys()))
    print("ALL values in mydata")
    print(list(db.values()))
    print()

    for key in db:
        print(f"KEY: {key}")
        print(f"VALUE: {db[key]}")
        print("-" * 40)


cats = [{'name': 'Zophie', 'desc': 'chubby'}, {'name': 'Pooka', 'desc': 'fluffy'}]
# sort dic with the alphabet letter
print(pprint.pformat(cats))

fileObj = open('myCats.py', 'w')
print(fileObj.write('cats = ' + pprint.pformat(cats) + '\n'))
fileObj.close()