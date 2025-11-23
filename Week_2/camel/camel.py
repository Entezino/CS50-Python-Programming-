
input_string = input('camelCase: ')
tmp = ''
for index,char in enumerate(input_string):
    if not char.isupper():
        tmp += char
    else:
        tmp += '_' + char.lower()

print(f'snake_case: {tmp}')
