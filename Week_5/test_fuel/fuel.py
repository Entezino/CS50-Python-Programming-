def main():
    while True:
        try:
            fraction = input("Fraction: ").strip()
            percent = convert(fraction)
            print(gauge(percent))
            break
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):

    if "/" not in fraction:
        raise ValueError("Not a fraction")

    x_str, y_str = fraction.split("/", 1)

    try:
        x = int(x_str)
        y = int(y_str)
    except ValueError:
        raise ValueError("Non-integer component")

    if y == 0:
        raise ZeroDivisionError("Denominator is zero")

    if x < 0 or y < 0 or x > y:
        raise ValueError("Out-of-range fraction")

    return round((x / y) * 100)


def gauge(percentage):

    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


if __name__ == "__main__":
    main()
