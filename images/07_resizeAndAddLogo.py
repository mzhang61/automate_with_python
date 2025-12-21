import os
from PIL import Image

"""
This script resizes all PNG/JPG images in the current directory and adds the cat logo 
to the bottom-right corner of each image, except the logo file itself.
"""

SQUARE_FIT_SIZE = 300
LOGO_FILENAME = 'catlogo.png'
OUTPUT_DIR = 'widthLogo'

# Create output directory if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

logoIm = Image.open(LOGO_FILENAME)
logoWidth, logoHeight = logoIm.size

# Loop over all files in the working directory
for filename in os.listdir('.'):

    # Skip non-images and the logo file itself
    if not (filename.endswith('.png') or filename.endswith('.jpg')) or filename == LOGO_FILENAME:
        continue

    im = Image.open(filename)
    width, height = im.size

    # Check if image needs to be resized
    if width > SQUARE_FIT_SIZE and height > SQUARE_FIT_SIZE:
        print('Resizing %s...' % filename)

        if width > height:
            height = int((SQUARE_FIT_SIZE / width) * height)
            width = SQUARE_FIT_SIZE
        else:
            width = int((SQUARE_FIT_SIZE / height) * width)
            height = SQUARE_FIT_SIZE

        im = im.resize((width, height))

    # Add the logo
    print('Adding logo to %s...' % filename)
    im.paste(logoIm, (width - logoWidth, height - logoHeight), logoIm)

    # Save changes
    im.save(os.path.join(OUTPUT_DIR, filename))