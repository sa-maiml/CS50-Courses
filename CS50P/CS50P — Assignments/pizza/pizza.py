import tabulate
import sys
import csv


def main():
    output()


def validate_argv():

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    else:
        if not sys.argv[1].endswith(".csv"):
            sys.exit("Not a CSV file")

        return True


def output():

    if validate_argv():

        try:
            with open(sys.argv[1], "r") as file:
                reader = csv.reader(file)
                data = list(reader)

        except FileNotFoundError:
            sys.exit("File does not exist")

        print(tabulate.tabulate(data,
                                headers="firstrow", tablefmt="grid"))


if __name__ == "__main__":
    main()
