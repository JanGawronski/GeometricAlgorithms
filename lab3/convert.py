from PIL import Image

# Open the images
image1 = Image.open("./polygonD/1.png")
image2 = Image.open("./polygonD/2.png")
image3 = Image.open("./polygonD/3.png")
image4 = Image.open("./polygonD/4.png")

# Get the size of the images
width, height = image1.size

# Create a new image with the appropriate size
new_image = Image.new('RGB', (2 * width, 2 * height))

# Paste the images into the new image
new_image.paste(image1, (0, 0))
new_image.paste(image2, (width, 0))
new_image.paste(image3, (0, height))
new_image.paste(image4, (width, height))

# Save the new image
new_image.save('polygonDsteps.png')