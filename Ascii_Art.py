from PIL import Image
import shutil

img = Image.open("lord krishna.jpg").convert("RGB")

# Terminal full width
width = shutil.get_terminal_size().columns
height = int(img.height * width / img.width * 0.45)

img = img.resize((width, height))

chars = "@#*:. "

for y in range(height):
    for x in range(width):
        r, g, b = img.getpixel((x, y))

        brightness = (r + g + b) // 3
        index = brightness * (len(chars) - 1) // 255
        char = chars[index]

        print(f"\033[38;2;{r};{g};{b}m{char}", end="")

    print()

print("\033[0m")
