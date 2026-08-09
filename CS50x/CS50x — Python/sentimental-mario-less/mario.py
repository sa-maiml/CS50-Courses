def main():
    # 1. get int between 1 and 8
    # 2. print pyramid with that height
    height = get_int()
    pyramid(height)


def get_int():
    while True:
        try:
            height = int(input("Height: "))
            if 8 >= height > 0:
                return height
        except ValueError:
            print("Height must be an integer between 1 and 8.")


def pyramid(height):
    for i in range(1, height + 1):
        print(" " * (height - i) + "#" * i)


if __name__ == "__main__":
    main()
