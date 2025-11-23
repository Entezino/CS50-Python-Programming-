def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_letter_number(s):
    letters = ''
    numbers = ''

    for char in s:
        if char.isalpha():
            letters += char

        if char.isnumeric():
            numbers += char

    return letters + numbers == s


def check_len(s):
    return 2 <= len(s) <= 6

def is_start_with_2_letters(s):
    return s[:2].isalpha()


def is_number_start_with_zero(s):
    for char in s:
        if char.isnumeric():
            return char == '0'
    return False


def only_letters_and_numbers(s):
    return s.isalnum()



def is_valid(s):
    return only_letters_and_numbers(s) and check_len(s) and is_start_with_2_letters(s) and is_letter_number(s) and not is_number_start_with_zero(s)





if __name__ == '__main__':
    main()
