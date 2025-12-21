from PIL import Image

adIm = Image.open("ad.png")
faceIm = adIm.crop((50, 50, 150, 150))

adImWidth, adImHeight = adIm.size
faceImWidth, faceImHeight = faceIm.size

adCopy = adIm.copy()

# title the cropped image
for left in range(0, adImWidth, faceImWidth):
    for top in range(0, adImHeight, faceImHeight):
        print(left, top)
        adCopy.paste(faceIm, (left, top))
adCopy.save("ad_titled.png")


# .resize(width, height)
