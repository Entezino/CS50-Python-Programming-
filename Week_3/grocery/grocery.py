Result_Dict = {}

while True:
    try:
        User_Input = input().strip().upper()

        Result_Dict[User_Input] = Result_Dict.get(User_Input, 0) + 1

        continue

    except EOFError:
        break

for k, v in sorted(Result_Dict.items()):
    print(f'{v} {k}')

