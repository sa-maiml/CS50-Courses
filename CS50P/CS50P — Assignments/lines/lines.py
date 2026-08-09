import sys


def main():
    print(count_lines())


def count_lines():

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")
    else:
        try:
            with open(sys.argv[1], "r") as file:
                amount_lines = 0
                for line in file:
                    clean_line = line.strip()
                    if clean_line:
                        if clean_line.startswith("#"):
                            continue
                        else:
                            amount_lines += 1
                    else:
                        continue
        except FileNotFoundError:
            sys.exit("File does not exist")
        else:
            return amount_lines


if __name__ == "__main__":
    main()
