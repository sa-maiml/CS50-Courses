#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

float count_letters(string text);
float count_words(string text);
float count_sentences(string text);

int main(void) {
  // Prompt the user for some text
  string text = get_string("Text: ");

  // Count the number of letters, words, and sentences in the text
  float letters = count_letters(text);
  float words = count_words(text);
  float sentences = count_sentences(text);

  // Compute the Coleman-Liau index

  float L = (count_letters(text) / count_words(text)) * 100;
  float S = (count_sentences(text) / count_words(text)) * 100;
  int index = round(0.0588 * L - 0.296 * S - 15.8);

  // Print the grade level
  if (index >= 16) {
    printf("Grade 16+\n");
  } else if (index < 1) {
    printf("Before Grade 1\n");
  } else {
    printf("Grade %i\n", index);
  }
}

float count_letters(string text) {
  // Return the number of letters in text
  int amount_letters = 0;
  for (int i = 0, len = strlen(text); i < len; i++) {
    if (isalpha(text[i])) {
      amount_letters++;
    }
  }

  return amount_letters;
}

float count_words(string text) {
  // Return the number of words in text
  // End of word is marked by a space (or 32)
  int amount_words = 0;
  bool in_word = false;

  for (int pos = 0, len = strlen(text); pos <= len; pos++) {
    char letter = text[pos];

    if (in_word) {
      if (letter == '\0') {
        amount_words++;
        in_word = false;
      } else if (letter == 32) {
        amount_words++;
        in_word = false;
      }
    } else if (isalpha(letter)) {
      in_word = true;
    }
  }

  return amount_words;
}

float count_sentences(string text) {
  // Return the number of sentences in text
  int amount_sentences = 0;

  for (int pos = 0, len = strlen(text); pos < len; pos++) {
    char letter = text[pos];

    if (letter == '.' || letter == '?' || letter == '!') {
      amount_sentences++;
    }
  }

  return amount_sentences;
}
