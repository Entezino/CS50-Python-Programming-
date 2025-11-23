
def main():
    converted_time = convert(input('What time is it? ').strip().lower())

    if 7 <= converted_time <= 8:
        print("breakfast time")
    elif 12 <= converted_time <= 13:
        print("lunch time")
    elif 18 <= converted_time <= 19:
        print("dinner time")



def convert(time):

    if any(x in time for x in ["pm", "p.m."]):

        for token in ["pm", "p.m"]:
            time = time.replace(token,'')

        hours, minutes = time.split(':')
        return int(hours) + 12 + int(minutes)/60


    else:
        for token in ["am", "a.m."]:
            time = time.replace(token,'')
        hours, minutes = time.split(':')
        return int(hours) + int(minutes)/60


if __name__ == "__main__":
    main()
