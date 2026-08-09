import sys
from PIL import Image, ImageOps
import os


def main():
    if commandline_validation():
        try:
            shirt = Image.open("shirt.png")
            person = Image.open(sys.argv[1])

            resized_person = ImageOps.fit(person, shirt.size)
            resized_person.paste(shirt, (0, 0), shirt)
            resized_person.save(sys.argv[2])
        except FileNotFoundError:
            sys.exit("File does not exist")


def commandline_validation():
    if len(sys.argv) != 3:
        sys.exit("Invalid command-line arguments length")

    ext_1 = os.path.splitext(sys.argv[1])[1].lower()
    ext_2 = os.path.splitext(sys.argv[2])[1].lower()
    valid_ext = (".jpg", ".jpeg", ".png")

    if ext_1 not in valid_ext or ext_2 not in valid_ext:
        sys.exit("Invalid extension")

    if ext_1 != ext_2:
        sys.exit("Extensions don't match")

    return True


if __name__ == "__main__":
    main()
