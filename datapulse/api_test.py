import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )

    response.raise_for_status()

    user = response.json()

    print(user["name"])
    print(user["email"])

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)