list_of_names = []
while True:
    try:
        list_of_names.append(input())

    except EOFError:
        break


count = len(list_of_names)

if count == 1:
    output = list_of_names[0]
elif count == 2:
    output = f'{list_of_names[0]} and {list_of_names[1]}'
else:
    output = ", ".join(list_of_names[:-1]) + f", and {list_of_names[-1]}"


print(f"Adieu, adieu, to {output}")

















