import inflect


def main():

    # 1. Prompt user for names
    names = list()

    while True:
        try:
            user_input = input("Name: ")
            names.append(user_input)

    # 2. EOF Error
        except EOFError:
            # 3. Output with inflect
            p = inflect.engine()
            print()
            print(f"Adieu, adieu, to", p.join(names))
            break


if __name__ == "__main__":
    main()
