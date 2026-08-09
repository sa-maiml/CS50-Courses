def main():
    amount = get_amount()
    # --> int [] quarters(float amount);
    amount_quarters, amount = quarters(amount)
    amount_dimes, amount = dimes(amount)
    amount_nickels, amount = nickels(amount)
    amount_pennies, amount = pennies(amount)

    total_coins = amount_quarters + amount_dimes + amount_nickels + amount_pennies
    print(total_coins)


def get_amount():
    while True:
        try:
            change = float(input("Change owed: "))
            change = int(change * 100)
            if change > 0:
                return change
        except ValueError:
            print("Change must be an integer.")


def quarters(amount):
    quarters = 0
    while amount >= 25:
        amount -= 25
        quarters += 1

    return quarters, amount


def dimes(amount):
    dimes = 0
    while amount >= 10:
        amount -= 10
        dimes += 1

    return dimes, amount


def nickels(amount):
    nickels = 0
    while amount >= 5:
        amount -= 5
        nickels += 1

    return nickels, amount


def pennies(amount):
    pennies = 0
    while amount >= 1:
        amount -= 1
        pennies += 1

    return pennies, amount


if __name__ == "__main__":
    main()
