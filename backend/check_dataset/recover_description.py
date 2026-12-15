import json
import requests
from pprint import pprint

with open(
    "../dataset/books/missing_description_samples.json",
    "r",
    encoding="utf-8"
) as file:
    books = json.load(file)

print("Sample size:", len(books))

books.reverse()
for book in books:

    isbn = book["isbn13"] or book["isbn"]

    if isbn:
        break

print("Title:", book["title"])
print("Work ID:", book["work_id"])
print("ISBN:", isbn)


url = f"https://openlibrary.org/isbn/{isbn}.json"

response = requests.get(url, timeout=15)

print("Status code:", response.status_code)

response.raise_for_status()

edition = response.json()

pprint(edition)



import time

time.sleep(1.1)

work_key = edition["works"][0]["key"]

url = f"https://openlibrary.org{work_key}.json"

response = requests.get(url, timeout=15)
response.raise_for_status()

work = response.json()

print()
pprint(work)


description = work.get("description", "")

if isinstance(description, dict):
    description = description.get("value", "")

print("\nOriginal title:", book["title"])
print("Recovered title:", work.get("title"))
print("Recovered description:", description)