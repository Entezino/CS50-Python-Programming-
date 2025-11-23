
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):

    pattern = r'<iframe[^>]*\s+src="https?://(?:www\.)?youtube\.com/embed/([\w-]+)"[^>]*>'

    match = re.search(pattern, s)

    if match:
        tmp = match.group(1)
        return f'https://youtu.be/{tmp}'
    else:
        return None






if __name__ == "__main__":
    main()
