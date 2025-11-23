
total_user_paymnet = 0

while total_user_paymnet < 50:
    print(f'Amount Due: {50 - total_user_paymnet}')

    while True:
        try:
            x = int(input('Insert Coin: '))
            if x in [5, 10, 25]:
                break
            else:
                print(f'Amount Due: {50 - total_user_paymnet}')

        except:
                pass
    total_user_paymnet += x


print(f'Change owed: {total_user_paymnet - 50}')
