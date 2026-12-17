import json
import requests
from pprint import pprint

with open(
    "../dataset/books/missing_description_samples.json",
    "r",
    encoding="utf-8"
) as file:
    books = json.load(file)

import time


def recover_description(isbn):

    url = f"https://openlibrary.org/isbn/{isbn}.json"

    time.sleep(1.1)
    response = requests.get(url, timeout=15)

    if response.status_code == 404:
        return "not_found", ""

    response.raise_for_status()
    edition = response.json()

    description = edition.get("description", "")

    if not description and edition.get("works"):

        work_key = edition["works"][0]["key"]

        url = f"https://openlibrary.org{work_key}.json"

        time.sleep(1.1)
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        work = response.json()

        description = work.get("description", "")

    if isinstance(description, dict):
        description = description.get("value", "")

    if description.strip():
        return "recovered", description

    return "no_description", ""




from collections import Counter

results = Counter()

for book in books:

    isbn = book["isbn13"] or book["isbn"]

    if not isbn:
        results["no_isbn"] += 1
        continue

    try:
        status, description = recover_description(isbn)

    except requests.RequestException as error:
        print(error)
        status = "api_error"
        description = ""

    results[status] += 1

    print("Title:", book["title"])
    print("Status:", status)
    print("Description:", description[:300])
    print("-" * 60)


print("\nFINAL RESULTS:")

pprint(dict(results))

print(
    "Recovery rate:",
    results["recovered"] / len(books) * 100,
    "%"
)