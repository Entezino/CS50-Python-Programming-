import sys
import requests

try:
    n = float(sys.argv[1])
    response = requests.get(
        "https://rest.coincap.io/v3/assets/bitcoin?apiKey=999a58781efc013fad91f1ab363f5d3c600914ab911389536623ebccce8bbe33"
    )
    response.raise_for_status()
    content = response.json()
    price = float(content["data"]["priceUsd"])
    amount = price * n
    print(f"${amount:,.4f}")

except IndexError:
    sys.exit("Missing command-line argument")
except ValueError:
    sys.exit("Command-line argument is not a number")
except requests.RequestException as e:
    sys.exit(f"Error fetching Bitcoin price: {e}")
