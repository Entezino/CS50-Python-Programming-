import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):

    octet_pattern = r'(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])'



    pattern = re.search(f'^{octet_pattern}\\.{octet_pattern}\\.{octet_pattern}\\.{octet_pattern}$', ip)


    if pattern:
        octets = ip.split('.')
        for octet in octets:
            if len(octet) > 3 or (octet != '0' and octet.startswith('0')):
                return False
        return True
    else:
        return False



if __name__ == "__main__":
    main()
