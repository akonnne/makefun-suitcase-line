import os, textwrap
from PIL import Image, ImageDraw, ImageFont
SENTENCE = "My charger whispered from the suitcase: you packed three outfits for two days, but forgot me until the hotel."
print(SENTENCE)
img = Image.new("RGB", (1024, 1024), (245, 238, 220))
d = ImageDraw.Draw(img)
d.rounded_rectangle((212, 430, 812, 900), 45, fill=(64, 110, 160), outline=(30, 45, 70), width=10)
d.rounded_rectangle((412, 350, 612, 450), 35, outline=(30, 45, 70), width=18)
d.rectangle((320, 430, 380, 900), fill=(240, 180, 70))
d.rectangle((644, 430, 704, 900), fill=(240, 180, 70))
d.ellipse((452, 600, 572, 720), fill=(255, 255, 255), outline=(30, 45, 70), width=8)
d.line((482, 625, 482, 665), fill=(30, 45, 70), width=10)
d.line((542, 625, 542, 665), fill=(30, 45, 70), width=10)
d.line((512, 640, 512, 700), fill=(30, 45, 70), width=10)
try:
    font = ImageFont.load_default(size=44)
except TypeError:
    font = ImageFont.load_default()
y = 60
for line in textwrap.wrap(SENTENCE, width=34):
    box = d.textbbox((0, 0), line, font=font)
    d.text(((1024 - (box[2] - box[0])) / 2, y), line, fill=(25, 30, 45), font=font)
    y += 58
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
