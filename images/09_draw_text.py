from PIL import Image, ImageDraw, ImageFont
import os

# 1) Create a new 200x200 RGBA image with a white background
im = Image.new("RGBA", (200, 200), "white")

# 2) Create a drawing object (a "pen") for this image
draw = ImageDraw.Draw(im)

# 3) Draw text at position (x=20, y=150)
#    (20, 150) means: 20 pixels from the left, 150 pixels from the top
draw.text((20, 150), "Hello", fill="purple")

# 4) Try to load a TrueType font (Arial). If not found, fall back to default font.
#    The number 32 is the font size (bigger number = bigger text).
font_size = 32

possible_font_paths = [
    # macOS common locations
    "/Library/Fonts/Arial.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    # Windows common location (may vary)
    "C:\\Windows\\Fonts\\arial.ttf",
    # Linux common location (may vary)
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]

arial_font = None
for path in possible_font_paths:
    if os.path.exists(path):
        arial_font = ImageFont.truetype(path, font_size)
        break

if arial_font is None:
    # Fallback: Pillow's built-in default font (smaller, but always works)
    arial_font = ImageFont.load_default()

# 5) Draw another text at position (x=100, y=150) using the loaded font
draw.text((100, 150), "Howdy", fill="gray", font=arial_font)

# Save the image to a file
im.save("text.png")

print("Saved as text.png")