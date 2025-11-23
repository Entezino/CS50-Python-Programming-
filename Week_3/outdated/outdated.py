Months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


while True:
    try:
        User_Input = input('Date: ')

        if any(month in User_Input for month in Months ):
             m, d, year = User_Input.split()
             month =  Months.index(m.capitalize()) + 1
             if ',' not in d:
                 raise ValueError
             day = d.replace(',','')
             month, day, year = map(int, [month, day, year])


        else:
            month, day, year = map(int, User_Input.split('/'))

        if not 1 <= month <= 12 or  not 1 <= day <= 31:
            raise ValueError

        print(f'{year:04d}-{month:02d}-{day:02d}')
        break

    except:
        pass
