import pyfiglet
import sys
import random


class FigletApp:
    def __init__(self):
        self.figlet = pyfiglet.Figlet()
        self.font = None

    def validate_args(self):
        if len(sys.argv) not in (1, 3):
            sys.exit("Invalid usage")

        if len(sys.argv) == 1:
            self.font = random.choice(self.figlet.getFonts())
        elif len(sys.argv) == 3:
            if sys.argv[1] in ("-f", "--font") and sys.argv[2] in self.figlet.getFonts():
                self.font = sys.argv[2]
            else:
                sys.exit("Invalid usage")

    def run(self):
        self.validate_args()
        self.figlet.setFont(font=self.font)

        user_input = input("Input: ")

        print("Output:")
        print(self.figlet.renderText(user_input))


def main():
    app = FigletApp()
    app.run()


if __name__ == "__main__":
    main()
