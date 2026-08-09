def option(prompt, dict_choices):
    print(prompt)
    print("-" * 50)
    for n, choice in enumerate(dict_choices.keys()):
        print(f"{n + 1}. {choice}")
    print("Please pick one option.")
    print("-" * 50)
    while True:
        choice = input("Choice: ")
        try:
            choice = int(choice)
        except ValueError:
            print("Please type the corresponding number to the option.")
            continue
        else:
            if 0 < choice < len(dict_choices) + 1:
                index = choice - 1
                list_of_functions = list(dict_choices.values())
                func = list_of_functions[index]
                func()
                return
            else:
                print("Please pick one of the options!")


def main():  # test-block
    ...


if __name__ == "__main__":
    main()
