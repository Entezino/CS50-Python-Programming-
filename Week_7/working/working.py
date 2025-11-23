import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = re.search(r'^(1[0-2](?::[0-5][0-9])?\s(?:AM|PM)|[1-9](?::[0-5][0-9])?\s(?:AM|PM))\s+to\s+(1[0-2](?::[0-5][0-9])?\s(?:AM|PM)|[1-9](?::[0-5][0-9])?\s(?:AM|PM))$',s)

    if pattern:
        hour_in, part_in = pattern.group(1).strip().split(' ')
        hour_out, part_out = pattern.group(2).strip().split(' ')

        if ':' not in hour_in:
            hour_in += ':00'
        if ':' not in hour_out:
            hour_out += ':00'


        In, Out = hour_in, hour_out

        if part_in == 'PM':
            In = str(int(hour_in.split(':')[0]) + 12) + ':' + hour_in.split(':')[1]

        if part_out == 'PM':
            Out = str(int(hour_out.split(':')[0]) + 12) + ':' + hour_out.split(':')[1]


        In = to_24hr_format(hour_in, part_in)
        Out = to_24hr_format(hour_out, part_out)

        return f'{In} to {Out}'

    else:
        raise ValueError


def to_24hr_format(hour_str, part):
    hour, minute = hour_str.split(':')
    hour = int(hour)


    if part == 'PM':
        if hour != 12:
            hour += 12
    elif part == 'AM' and hour == 12:
        hour = 0

    return f"{hour:02}:{minute}"


if __name__ == "__main__":
    main()
