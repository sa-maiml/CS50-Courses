def main():
    print(convert(input("camelCase: ")))


def convert(camelCase):
    snake = ""

    for letter in camelCase:
        if letter.isupper():
            snake = snake + "_" + letter.lower()
        else:
            snake = snake + letter

    return snake


if __name__ == "__main__":
    main()
