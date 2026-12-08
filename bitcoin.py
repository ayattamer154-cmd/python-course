import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    coin = float(sys.argv[1])

    response = requests.get(
        "https://priceb.tc/api/price?currency=USD",
        timeout=10
    )
    response.raise_for_status()

    data = response.json()
    rate = float(data["priceUsd"])

    total = coin * rate

    print(f"${total:,.4f}")

except ValueError:
    sys.exit("Command-line argument must be a number")

except requests.RequestException:
    sys.exit("Error: Unable to connect to API")

except (KeyError, TypeError):
    sys.exit("Error: Invalid API response")