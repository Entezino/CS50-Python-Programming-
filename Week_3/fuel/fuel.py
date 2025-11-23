
def main():
    percent = get_percentage()

    if percent <= 1:
        print('E')
    elif percent >= 99:
        print('F')
    else:
        print(f'{percent}%')





def get_percentage():
    while True:
        try:
            x, y = map(int, input('Fraction: ').split('/'))

            if x < 0 or y < 0 or x > y:
                raise ValueError

            return round((x / y) * 100)

        except (ValueError, ZeroDivisionError):
            pass

if __name__ == '__main__':
    main()


