from PIL import Image

# keep original
purpleIm = Image.open('zophine.jpg')
catCopyIm = purpleIm.copy()
catCopyIm.save('zophine_copy.jpg')

pIm = purpleIm.crop((335, 345, 565, 560))
print(pIm.size)

catCopyIm.paste(purpleIm, (0,0))
# paste pIm into catCopyIm
catCopyIm.paste(pIm, (400, 500))
catCopyIm.save('pasted.png')
