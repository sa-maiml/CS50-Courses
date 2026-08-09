def main():
    time = input("What times is it? ")
    t = convert(time)
    if 7 <= t <= 8:
        print("breakfast time")
    elif 12 <= t <= 13:
        print("lunch time")
    elif 18 <= t <= 19:
        print("dinner time")
    else:
        None


def convert(time):
    time = time.split(":")
    t = float(time[0]) + (float(time[1]) / 60)
    return t


if __name__ == "__main__":
    main()
