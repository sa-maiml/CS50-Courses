import emoji


def main():
    e = input("Input: ").strip()

    e_output = emoji.emojize(e, language="alias")

    print(f"Output: {e_output}")


if __name__ == "__main__":
    main()
