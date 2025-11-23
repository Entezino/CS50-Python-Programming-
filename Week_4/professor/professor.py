import random


def main():

    level = get_level()
    rounds = 10
    score = 0

    for _ in range(rounds):
        x = generate_integer(level)
        y = generate_integer(level)
        attempts = 0

        while attempts < 3:
            try:
                ans = int(input(f"{x} + {y} = "))
                if ans == x + y:
                    score += 1
                    break
                else:
                    print("EEE")
                    attempts += 1
            except ValueError:
                print("EEE")
                attempts += 1

        if attempts == 3:
            print(f"{x} + {y} = {x + y}")

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input('level: '))
            if level not in [1,2,3]:
                raise ValueError
            return level

        except ValueError:
            pass

        except:
            pass



def generate_integer(level):

    lower = 0 if level == 1 else 10 ** (level - 1)
    upper = (10 ** level) - 1

    return random.randint(lower, upper)




if __name__ == "__main__":
    main()
