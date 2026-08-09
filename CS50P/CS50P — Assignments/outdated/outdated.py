def main():

    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    while True:
        date = input("Date: ").strip()

        if "/" in date:
            try:
                parts = date.split("/")
                if len(parts) != 3:
                    continue

                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year:04d}-{month:02d}-{day:02d}")
                    break

            except ValueError:
                continue

        else:

            if "," not in date:
                continue

            try:

                clean_date = date.replace(",", " ")
                parts = clean_date.split()

                if len(parts) != 3:
                    continue

                month, day, year = parts
                month = month.title()
                day = int(day.strip())
                year = int(year.strip())
                if month in months:
                    month = months.index(month) + 1
                if 1 <= day <= 31:
                    print(f"{year:04d}-{month:02d}-{day:02d}")
                    break

            except ValueError:
                continue


if __name__ == "__main__":
    main()
