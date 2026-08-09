def main():

    menu = {
        "baja taco": 4.25,
        "burrito": 7.50,
        "bowl": 8.50,
        "nachos": 11.00,
        "quesadilla": 8.50,
        "super burrito": 8.50,
        "super quesadilla": 9.50,
        "taco": 3.00,
        "tortilla salad": 8.00
    }

    total = 0.0

    while True:
        try:
            item = input("Item: ").lower()

        except EOFError:
            break
        else:
            if item in menu:
                total = total + menu[item]
                print(f"Total: ${format(total, ".2f")}")


if __name__ == "__main__":
    main()
