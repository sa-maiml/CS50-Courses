def main():
    user_input = input("Input: ")
    print(shorten(user_input))


def shorten(word):
    line = ""

    for character in word:
        if character not in ("a", "e", "u", "i", "o", "A", "E", "U", "I", "O"):
            line += character
        else:
            continue

    return line


if __name__ == "__main__":
    main()
