import gzip
import json
from datasets import load_dataset
from pprint import pprint

catalog = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_catalog",
    split="train"
)

with open(
        "../dataset/books/recovered_books.json",
    "r",
    encoding="utf-8"
) as file:
    recovered_books = json.load(file)


missing_work_ids = set()

for row in catalog:

    work_ids = row["goodreads_work_ids"].split(",")

    for work_id in work_ids:

        work_id = work_id.strip()

        if work_id not in recovered_books:
            missing_work_ids.add(work_id)

print("Missing works:", len(missing_work_ids))


missing_language = {}
other_language = {}
missing_description = {}

with gzip.open(
        "../dataset/books/goodreads_books.json.gz",
    "rt",
    encoding="utf-8"
) as file:

    for line in file:

        book = json.loads(line)

        work_id = book["work_id"]

        if work_id not in missing_work_ids:
            continue

        language = book["language_code"]
        description = book["description"].strip()

        # Group C
        if not description:

            missing_description[work_id] = book

        # Group A
        elif language == "":

            missing_language[work_id] = book

        # Group B
        elif language != "eng":

            other_language[work_id] = book



print("Missing language:", len(missing_language))
print("Other language:", len(other_language))
print("Missing description:", len(missing_description))


def inspect_books(books):

    for book in list(books.values())[:5]:

        print("Title:", book["title"])
        print("Work ID:", book["work_id"])
        print("Book ID:", book["book_id"])
        print("Language:", repr(book["language_code"]))
        print("Description:", book["description"][:500])
        print("-" * 60)


print("\nGROUP A:")
inspect_books(missing_language)

print("\nGROUP B:")
inspect_books(other_language)

print("\nGROUP C:")
inspect_books(missing_description)


print()
group_a = set(missing_language.keys())
group_b = set(other_language.keys())
group_c = set(missing_description.keys())

print("A and B:", len(group_a & group_b))
print("A and C:", len(group_a & group_c))
print("B and C:", len(group_b & group_c))

print("All three:", len(group_a & group_b & group_c))

found_work_ids = group_a | group_b | group_c

not_found_work_ids = missing_work_ids - found_work_ids

print()
print("Unique classified works:", len(found_work_ids))
print("Unclassified works:", len(not_found_work_ids))


import random

no_description = group_c - group_a - group_b

random.seed(42)

sample_ids = random.sample(
    sorted(no_description),
    20
)

for work_id in sample_ids:

    book = missing_description[work_id]

    print("Title:", book["title"])
    print("Work ID:", work_id)
    print("ISBN:", book["isbn"])
    print("ISBN-13:", book["isbn13"])
    print("-" * 60)

sample_books = []

for work_id in sample_ids:
    sample_books.append(missing_description[work_id])

with open(
    "../dataset/books/missing_description_samples.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        sample_books,
        file,
        ensure_ascii=False,
        indent=4
    )