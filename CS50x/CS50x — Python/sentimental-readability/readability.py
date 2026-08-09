def main():
    # 1. prompt user for text
    # 2. count letters, words, sentences
    # 3. CL index
    # 4. print result
    text = input("Text: ")

    amount_letters = count_letters(text)
    amount_words = count_words(text)
    amount_sentences = count_sentences(text)

    L = (amount_letters / amount_words) * 100
    S = (amount_sentences / amount_words) * 100
    index = round(0.0588 * L - 0.296 * S - 15.8)

    if index >= 16:
        print("Grade 16+")
    elif index < 1:
        print("Before Grade 1")
    else:
        print(f"Grade {index}")


def count_letters(text):
    amount_letters = 0
    for char in text:
        if char.isalpha():
            amount_letters += 1

    return amount_letters


def count_words(text):
    amount_words = 0
    in_word = False
    for char in text:
        if in_word:
            if char in [" ", "!", ".", "?"]:
                amount_words += 1
                in_word = False
        else:
            if char.isalpha():
                in_word = True

    return amount_words


def count_sentences(text):
    amount_sentences = 0
    for char in text:
        if char in [".", "?", "!"]:
            amount_sentences += 1

    return amount_sentences


if __name__ == "__main__":
    main()
