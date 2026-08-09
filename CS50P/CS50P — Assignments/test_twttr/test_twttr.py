from twttr import shorten
import sys


def main():
    test_shorten_lowercase()
    test_shorten_uppercase()


def test_shorten_uppercase():
    try:
        assert shorten("TWITTER") == "TWTTR"
    except AssertionError:
        sys.exit("TWITTER is not TWTTR.")


def test_shorten_lowercase():
    try:
        assert shorten("twitter") == "twttr"
    except AssertionError:
        sys.exit("twitter is not twttr.")


def test_shorten_numbers():
    try:
        assert shorten("CS50") == "CS50"
    except AssertionError:
        sys.exit("CS50 is not CS50.")


def test_shorten_punctuation():
    try:
        assert shorten("hello, world!") == "hll, wrld!"
    except AssertionError:
        sys.exit("hello, world! is not hll, wrld!.")


if __name__ == "__main__":
    main()
