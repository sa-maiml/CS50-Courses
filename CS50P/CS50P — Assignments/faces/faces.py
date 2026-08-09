def convert(str):
    str = str.replace(":)", "🙂")
    str = str.replace(":(", "🙁")
    return str


def main():
    print(convert(input()))


if __name__ == "__main__":
    main()
