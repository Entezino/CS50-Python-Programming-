from tabulate import tabulate
import csv

import sys

try:

    if len(sys.argv) < 2:
        print('Too few command-line arguments')
        sys.exit(1)

    if len(sys.argv) > 2:
        print('Too many command-line arguments')
        sys.exit(1)

    file_name = sys.argv[1]


    if file_name.lower().split('.')[-1] != 'csv':
        print('Not a CSV file')
        sys.exit(1)



    with open(file_name, 'r', newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print(tabulate(rows, headers="keys", tablefmt='grid'))

except FileNotFoundError:
    print('File does not exist')
    sys.exit(1)











