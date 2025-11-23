

def main():
    User_Input = input('Input: ')
    print(f'Output: {shorten(User_Input)}')



def shorten(word):
    tmp = ''
    for char in word:
        if char.lower() not in ['a', 'e', 'i', 'o', 'u']:
            tmp +=  char
        else:
            continue
    return tmp


if __name__ == "__main__":
    main()

