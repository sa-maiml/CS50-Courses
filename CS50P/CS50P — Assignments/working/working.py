import re
import sys


def main():
    try:
        print(convert(input("Hours: ")))
    except ValueError:
        sys.exit("ValueError")


def convert(s):
    time_pattern = r"([1-9]|1[0-2])(:[0-5][0-9])? (AM|PM)"

    if match := re.search(rf"^{time_pattern} to {time_pattern}$", s):

        h1, m1, p1 = match.group(1), match.group(2), match.group(3)
        h2, m2, p2 = match.group(4), match.group(5), match.group(6)

        m1 = m1 if m1 else ":00"
        m2 = m2 if m2 else ":00"

        h1_24 = transform_hours(int(h1), p1)
        h2_24 = transform_hours(int(h2), p2)

        return f"{h1_24:02d}{m1} to {h2_24:02d}{m2}"
    else:
        raise ValueError


def transform_hours(hour, period):
    if period == "AM":
        return 0 if hour == 12 else hour
    else:  # PM
        return 12 if hour == 12 else hour + 12


if __name__ == "__main__":
    main()
