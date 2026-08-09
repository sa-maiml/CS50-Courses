def main():
    expression = input("Expression: ")
    expression = expression.split(" ")
    x = float(expression[0])
    y = expression[1]
    z = float(expression[2])
    if y == "+":
        print(float(x + z))
    elif y == "-":
        print(float(x - z))
    elif y == "/":
        print(float(x / z))
    elif y == "*":
        print(float(x * z))


if __name__ == "__main__":
    main()
