from datetime import date
import inflect
import sys


def main():
    print(calculate_timedelta(input("Date of Birth: ")))


def calculate_timedelta(DoB):  # DoB is in format of: YYYY-MM-DD
    if validate_input(DoB):

        date_today = date.today()
        past_date = date.fromisoformat(DoB)

        elapsed_time = date_today - past_date
        # In minutes:
        total_minutes = elapsed_time.days * 24 * 60

        p = inflect.engine()
        minutes_in_words = p.number_to_words(
            total_minutes, andword="").capitalize()

        return f"{minutes_in_words} minutes"

    else:
        sys.exit("Invalid date")


def validate_input(test_date):
    try:
        date.fromisoformat(test_date)
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    main()
