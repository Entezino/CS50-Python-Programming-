

User_Input = input('Input: ')

tmp = ''
for char in User_Input:
    if char.lower() not in ['a', 'e', 'i', 'o', 'u']:
        tmp +=  char
    else:
        continue


print(f'Output: {tmp}')
