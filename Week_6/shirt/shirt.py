
from PIL import Image, ImageOps
import sys

try:

    if len(sys.argv) < 3:
        print('Too few command-line arguments')
        sys.exit(1)

    if len(sys.argv) > 3:
        print('Too many command-line arguments')
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]


    if input_file.lower().split('.')[-1] not in ['jpg', 'jpeg', 'png']:
        print('Invalid input')
        sys.exit(1)

    if output_file.lower().split('.')[-1] not in ['jpg', 'jpeg', 'png']:
        print('Invalid ouput')
        sys.exit(1)

    if input_file.lower().split('.')[-1] != output_file.lower().split('.')[-1]:
        print('Input and output have different extensions')
        sys.exit(1)


    photo = Image.open(input_file)
    shirt = Image.open("shirt.png")

    fitted = ImageOps.fit(photo, shirt.size)

    fitted.paste(shirt, mask=shirt)

    fitted.save(output_file)

except FileNotFoundError:
    print('Input does not exist')
    sys.exit(1)
