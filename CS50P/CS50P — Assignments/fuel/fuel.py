def main():
    while True:
        fraction = input("Fraction: ")
        numbers = fraction.split("/")
        if len(numbers) != 2:
            continue
        x, y = numbers
        try:
            x = int(x)
        except ValueError:
            continue
        else:
            try:
                y = int(y)
            except ValueError:
                continue
            else:
                if x > y:
                    continue
                try:
                    decimal = x / y
                except ZeroDivisionError:
                    continue
                else:
                    percentage = decimal * 100
                    if 0 <= percentage <= 1:
                        print("E")
                        break
                    elif 99 <= percentage <= 100:
                        print("F")
                        break
                    elif percentage < 0 or percentage > 100:
                        continue
                    else:
                        print(f"{int(round(percentage, ndigits=0))}%")
                        break


if __name__ == "__main__":
    main()
