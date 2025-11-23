import inflect
import datetime
import re
import sys


def main():
    User_Input = input("Date of Birth: ")
    try:
        year, month, day = check_pattern(User_Input)
    except:
        sys.exit("Invalid Date")
    birth_date = datetime.date(int(year), int(month), int(day))
    now = datetime.date.today()
    diff = int((now - birth_date).days * 24 * 60)
    print(num_to_letter(diff))

def check_pattern(User_Input):
    pattern = re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", User_Input)
    if pattern:
        year, month, day = User_Input.split('-')
        return year, month, day


def num_to_letter(d):
    p = inflect.engine()
    diff_minutes_words = p.number_to_words(d, andword=" ")
    return diff_minutes_words.capitalize() + " minutes"


if __name__ == "__main__":
    main()




#     # validate format
#     pattern = re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", User_Input)
#     if not pattern:
#         print('Invalid date')
#         sys.exit()  # exit normally

#     minutes = calculate_minutes(User_Input)
#     print(num_to_letter(minutes))


# def calculate_minutes(birth_date):
#     # today at 00:00
#     now =  datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
#     #now = datetime.strptime(now, "%Y-%m-%d")
#     birthdate = datetime.strptime(birth_date, "%Y-%m-%d")

#     # difference in seconds → convert to minutes
#     return int((now - birthdate).total_seconds() // 60)


# def num_to_letter(d):
#     p = inflect.engine()
#     diff_minutes_words = p.number_to_words(d, andword=", ")
#     return diff_minutes_words.capitalize() + " minutes"



