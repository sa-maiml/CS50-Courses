import requests
import sys


def fetch_bitcoin_price():
    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey=602735427ff29b7cb78a4649203a61871cf7ef46c78d0d362c7c06c9f59bef24"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data_dict = response.json()

        price_string = data_dict["data"]["priceUsd"]
        return float(price_string)

    except requests.RequestException:
        sys.exit("API request failed")


def main():

    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")

    try:
        quantity = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
    else:
        total_cost = fetch_bitcoin_price() * quantity
        print(f"${total_cost:,.4f}")


if __name__ == "__main__":
    main()
