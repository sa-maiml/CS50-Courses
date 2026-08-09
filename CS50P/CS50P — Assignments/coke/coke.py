def main():
    amount = 50
    while amount > 0:
        print(f"Amount Due: {amount}")
        coin = int(input(f"Insert Coin: "))
        if coin == 25 or coin == 10 or coin == 5:
            amount -= coin
            continue
        else:
            continue
    print(f"Change Owed: {abs(amount)}")


if __name__ == "__main__":
    main()
