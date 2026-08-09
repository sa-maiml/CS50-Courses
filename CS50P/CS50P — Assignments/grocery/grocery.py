def main():

    grocery_list = dict()

    while True:
        try:
            item = input().strip().upper()

            if not item:
                continue

            if item in grocery_list:
                grocery_list[item] += 1
            else:
                grocery_list[item] = 1

        except EOFError:
            for sorted_item in sorted(grocery_list.keys()):
                print(f"{grocery_list[sorted_item]} {sorted_item}")

            break


if __name__ == "__main__":
    main()
