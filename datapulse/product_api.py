import requests
import time
def get_products():
    for attempt in range(3):
        try:
            response = requests.get(
                "https://fakestoreapi.com/products",
                timeout=10
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException:
            print(f"Request failed. Attempt {attempt + 1}/3")

            time.sleep(3)

    raise Exception("Could not retrieve products after 3 attempts.")
def is_valid_product(product):
    if not product.get("title"):
        return False, "Missing title"

    try:
        price = float(product["price"])
    except (ValueError, TypeError, KeyError):
        return False, "Invalid price"

    if price <= 0:
        return False, "Price must be greater than zero"

    return True, "Valid"


