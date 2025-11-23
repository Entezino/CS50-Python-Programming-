
import sys

try:

    if len(sys.argv) < 2:
        print('Too few command-line arguments')
        sys.exit(1)

    if len(sys.argv) > 2:
        print('Too many command-line arguments')
        sys.exit(1)

    file_name = sys.argv[1]


    if file_name.lower().split('.')[-1] != 'py':
        print('Not a Python file')
        sys.exit(1)



    with open(file_name, 'r') as f:
        rows = f.readlines()

    cnt = 0

    for row in rows:

        if row.strip().startswith('#') or row.strip() == '':
            pass

        else:
            cnt += 1

except FileNotFoundError:
    print('File does not exist')
    sys.exit(1)



print(cnt)








