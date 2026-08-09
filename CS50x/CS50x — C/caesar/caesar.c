#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, string argv[]) {

    if (argc != 2) {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    for (int i = 0, len = strlen(argv[1]); i < len; i++) {
        if (!(isdigit(argv[1][i]))) {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }

    const int key = atoi(argv[1]);

    string plaintext = get_string("plaintext:  ");

    printf("ciphertext: ");

    for (int pos = 0, len = strlen(plaintext); pos < len; pos++) {
        char p = plaintext[pos];

        if (isupper(p)) {
            char cipher_p = ((p - 'A') + key) % 26 + 'A';
            printf("%c", cipher_p);
        }
        else if (islower(p)) {
            char cipher_p = ((p - 'a') + key) % 26 + 'a';
            printf("%c", cipher_p);
        }
        else {
            printf("%c", p);
        }
    }

    printf("\n");
    return 0;
}