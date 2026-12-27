#  TZhis module is my first module to grasp the concept of computer vision and image processing.
# The module takes an image as input and converts it to greyscale using the weighted average formula. 
# The module uses the Python Imaging Library (PIL) to manipulate the image.
# 27th December 2026

from PIL import Image

img = Image.open("metro_image.png")

# image mode
img_mode = img.mode

# changing the image mode to RGB if it is not already in RGB
if img_mode != "RGB":
    img = img.convert("RGB")

width, height = img.size
pixels = img.load()

for i in range(width):
    for j in range(height):
        r,g,b = pixels[i, j]
        
        # using weighted formula to calculate the average value of the pixel
        average = int((r * 0.299) + (g * 0.587) + (b * 0.114))
        new_grey_value = (average, average, average)
        pixels[i, j] = new_grey_value
        # print(f"pixel at ({i}, {j}) changed to {new_grey_value}")

edited_image = img.save("edited_image2.png")
