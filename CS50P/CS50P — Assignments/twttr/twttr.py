def main():
    print(f"Output: {convert(input("Input: "))}")


def convert(input):

    line = ""

    for char in input:
        if char in ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U"):
            continue
        else:
            line += char

    return line


if __name__ == "__main__":
    main()
