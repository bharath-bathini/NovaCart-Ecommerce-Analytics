from pathlib import Path
from PIL import Image, ImageDraw

folder = Path("Visualizations")
files = [
    folder / f"Figure_{i}.png"
    for i in range(18, 28)
    if (folder / f"Figure_{i}.png").exists()
]

if not files:
    print("No images found for Figures 18–27.")
    raise SystemExit

thumb_width = 400
thumb_height = 280
label_height = 30
columns = 2
rows = (len(files) + columns - 1) // columns

sheet = Image.new(
    "RGB",
    (columns * thumb_width, rows * (thumb_height + label_height)),
    "white"
)
draw = ImageDraw.Draw(sheet)

for index, path in enumerate(files):
    image = Image.open(path).convert("RGB")
    image.thumbnail((thumb_width - 20, thumb_height - 20))

    x = (index % columns) * thumb_width
    y = (index // columns) * (thumb_height + label_height)

    draw.text((x + 10, y + 5), path.name, fill="black")

    image_x = x + (thumb_width - image.width) // 2
    image_y = y + label_height + (thumb_height - image.height) // 2

    sheet.paste(image, (image_x, image_y))

output = folder / "Figures_18_to_27_Contact_Sheet.png"
sheet.save(output)

print(f"Contact sheet saved: {output}")
print(f"Images included: {len(files)}")