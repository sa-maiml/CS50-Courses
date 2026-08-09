import csv
import sys


def main():
    if check_commandlines():
        try:
            with open(sys.argv[1], "r") as file_1:
                reader = csv.reader(file_1)
                data = list(reader)
        except FileNotFoundError:
            sys.exit("File does not exist")
        else:
            with open(sys.argv[2], "w") as file_2:
                file_2.write("first,last,house\n")  # header
                # data: [ { ["last, first", "house"] } --> person , ...]
                for person in data[1:]:
                    # --> creates ["last", "first"]
                    last, first = person[0].split(",")
                    file_2.write(
                        f"{first.strip()},{last.strip()},{person[1].strip()}\n")


def check_commandlines():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    else:
        return True


if __name__ == "__main__":
    main()
