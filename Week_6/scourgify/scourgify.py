import csv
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


    if input_file.lower().split('.')[-1] != 'csv':
        print('Not a CSV file')
        sys.exit(1)



    with open(input_file, 'r', newline='') as f_input:
        reader = csv.DictReader(f_input)
        rows = list(reader)

    with open(output_file, 'w', newline='') as f_output:
        writer = csv.writer(f_output)
        writer.writerow(['first', 'last', 'house'])


        for row in rows:
            name, house = row['name'], row['house']
            last, first = name.split(',')
            first = first.strip()
            writer.writerow([first, last, house])


except FileNotFoundError:
    print('File does not exist')
    sys.exit(1)











