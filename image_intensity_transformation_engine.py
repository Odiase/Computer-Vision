# This is the second project in my Computer Vision and Image Processing journey.
# This module takes an image as input and applies various intensity transformations to enhance the image.
# The module uses the Python Imaging Library (PIL) to manipulate the image.
# 27th December 2026 10:06pm

from PIL import Image

def check_image_mode(image: Image.image):
    """
    checks if an image mode is RGB and converts it
    to RGB if it is not.
    
    args:
        image: Image.image: The input image to check.
    returns:
        Image.image: The input image in RGB mode.
    """
    if image.mode != "RGB":
        image = image.convert("RGB")
    return image


def image_negative(image: str):
    """
    This function takes an image and applies the negative transformation
    to it, by subtracting each pixel value from 255.
    the resulting image is saved as 'negative_img.png'
    
    args:
        image: str: The path to the input image file.
    """
    if not image:
        raise ValueError("Input image cannot be None.")
    
    img = Image.open(image)
    width, height = img.size

    # image mode check
    img = check_image_mode(img)

    pixels = img.load()

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i,j]

            # apply negative transformation
            neg_rgb = (255-r, 255-g, 255-b)
            pixels[i,j] = neg_rgb
            print(f"pixel at ({i}, {j}) changed to {neg_rgb}")
        
    img.save("negative_img.png")


def brightness_adjustment(
    image: str,
    brightness_factor: int,
    increase: bool = True
):
    """
    This function takes an image nd applies brightness adjustment to it,
    by adding or subtracting a barightness factor to each pixel value.
    
    it also implements clipping to ensure pixel values do not exceed the valid range of 0-255.
    
    args:
        image: str: The path to the input image file.
        brightness_factor: int: The factor by which to adjust the brightness.
        increase: bool: Whether to increase or decrease the brightness. Default is True (increase).
    """
    
    if not image:
        raise ValueError("Input image cannot be None.")
    
    img = Image.open(image)
    img = check_image_mode(img)
    width, height = img.size
    pixels = img.load()

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i,j]


            # apply brightness adjustment with clipping
            if increase:
                r = min(r + brightness_factor, 255)
                g = min(g + brightness_factor, 255)
                b = min(b + brightness_factor, 255)
            else:
                r = max(r - brightness_factor, 0)
                g = max(g - brightness_factor, 0)
                b = max(b - brightness_factor, 0)
            print(f"pixel at ({i}, {j}) changed to ({r}, {g}, {b})")

            pixels[i,j] = (r, g, b)
    img.save("brightness_adjusted2_img.png")

brightness_adjustment("forest_image.png", 50, increase=False)
    




def main():
    pass
# image_negative("forest_image.png")
    