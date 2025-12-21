from PIL import ImageColor, Image
print(ImageColor.getcolor('red', 'RGBA'))
print(ImageColor.getcolor('chocolate', 'RGBA'))


img = Image.open("dog1.png")
crop = img.crop((30, 10, 90, 60))
# crop.show()

dogIm = Image.open("dog1.png")
print(dogIm)
print(dogIm.size)

width, height = dogIm.size
print(width, height)
print(dogIm.filename)
print(dogIm.format)
print(dogIm.format_description)

# converting rgba to rgb
rgbImage = dogIm.convert("RGB")
# onverting file type from png to belows
rgbImage.save('zophine.jpg')
rgbImage.save('out.bmp')
rgbImage.save('out.webp')

im = Image.new('RGBA', (100, 200), 'purple')
im.save('dog1.png')
im2 = Image.new('RGBA', (20, 20))
im2.save('transparentImage.png')

purple = Image.open('zophine.jpg')
croppedIm = purple.crop((335, 345, 565,560))
croppedIm.save('cropped.jpg')

