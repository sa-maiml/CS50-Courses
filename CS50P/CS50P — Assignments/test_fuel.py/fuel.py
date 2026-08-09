import sys


def main():
    while True:
        fraction = input("Fraction: ")
        try:
            percentage = convert(fraction)
            print(gauge(percentage))
            break
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):
    # Split string by the slash
    if "/" not in fraction:
        raise ValueError

    x_str, y_str = fraction.split("/")

    # Try converting to integers; raises ValueError automatically if they aren't digits
    try:
        x = int(x_str)
        if x < 0:
            raise ValueError
        y = int(y_str)
    except ValueError:
        raise ValueError

    # Explicit check for division by zero
    if y == 0:
        raise ZeroDivisionError

    # X cannot be greater than Y
    if x > y:
        raise ValueError

    # Calculate and round percentage to nearest integer
    return round((x / y) * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
