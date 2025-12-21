from PIL import Image, ImageColor

# Create a new 100x100 image in RGBA mode
# RGBA means Red, Green, Blue, Alpha (transparency)
im = Image.new('RGBA', (100, 100))

# -----------------------------
# Fill the TOP HALF of the image
# -----------------------------
# x goes from 0 to 99 (width)
# y goes from 0 to 49 (top half height)
for x in range(100):
    for y in range(50):
        # Set each pixel to a light gray color
        # Alpha is omitted, so Pillow automatically sets it to 255 (fully opaque)
        im.putpixel((x, y), (210, 210, 210))

# -----------------------------
# Fill the BOTTOM HALF of the image
# -----------------------------
# Convert a color name to an RGBA tuple
dark_gray = ImageColor.getcolor('darkgray', 'RGBA')

# y goes from 50 to 99 (bottom half height)
for x in range(100):
    for y in range(50, 100):
        # Set each pixel to dark gray
        im.putpixel((x, y), dark_gray)

# -----------------------------
# Check pixel values (optional)
# -----------------------------
# Top-left pixel (should be light gray)
print(im.getpixel((0, 0)))     # (210, 210, 210, 255)

# First pixel of the bottom half (should be dark gray)
print(im.getpixel((0, 50)))    # (169, 169, 169, 255)

# -----------------------------
# Save the image to a file
# -----------------------------
im.save('putPixel.png')