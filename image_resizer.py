from PIL import Image

path = input("Enter image path: ")
width = int(input("Enter new width: "))
height = int(input("Enter new height: "))

with Image.open(path) as image:
    resized = image.resize((width, height))
    resized.save("resized_image.png")

print("Image resized successfully!")
