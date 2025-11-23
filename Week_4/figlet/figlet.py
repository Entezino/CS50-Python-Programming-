from pyfiglet import Figlet
import sys
import random

def invalid_usage():
    print("Invalid usage")
    sys.exit(1)

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) == 1:
    font = random.choice(fonts)
elif len(sys.argv) == 3 and sys.argv[1] in ("-f", "--font"):
    if sys.argv[2] not in fonts:
        invalid_usage()
    font = sys.argv[2]
else:
    invalid_usage()

while True:
    try:
        text = input("Text: ").strip()
        if text:
            break

    except EOFError:
        sys.exit(1)

figlet.setFont(font=font)
print(figlet.renderText(text))
