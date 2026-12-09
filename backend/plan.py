# TODO: learn tools:
#  - (DONE) Use LangChain (to explore different LLMs and to ensure JSON-structured outputs)
#  - Use Docker

# TODO depth:
#  - Explore more LLM options
#  - Test Lunaria with a large number of users
#  - (DONE) Help RAG handle users writting explicit names (author, book titles) in free-text description
#  - (Optional) expand eval dataset or database
#  LEGENDARY QUEST ✨: Continual Learning

# TODO breadth:
#  - (DONE) Enable users to actually read books
#  - Hash users' password
#  - Upload Lunaria to Cloud
#  - Style: Decorate app with Lunaria style
#  - Use something to do Semantic Search
#  - Add settings: enable users to configure font size, background color (maybe I need something to store user's settings)

import gzip
import json
from time import perf_counter
from datasets import load_dataset

catalog = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_catalog",
    split="train"
)

recovered_books = {}
target_work_ids = set()

for row in catalog:
    work_ids = row["goodreads_work_ids"].split(",")

    for work_id in work_ids:
        target_work_ids.add(work_id.strip())

print("Target work IDs:", len(target_work_ids))

start = perf_counter()

with gzip.open(
    "dataset/books/goodreads_books.json.gz",
    "rt",
    encoding="utf-8"
) as file:

    for line in file:
        book = json.loads(line)

        work_id = book["work_id"]

        if work_id not in target_work_ids:
            continue

        if book["language_code"] != "eng":
            continue

        if not book["description"].strip():
            continue

        if work_id in recovered_books:
            continue

        recovered_books[work_id] = {
            "book_id": book["book_id"],
            "title": book["title"],
            "authors": book["authors"],
            "description": book["description"],
            "pages": book["num_pages"],
            "cover": book["image_url"]
        }

end = perf_counter()

print("Target works:", len(target_work_ids))
print("Recovered works:", len(recovered_books))
print("Execution time:", end - start, "seconds")