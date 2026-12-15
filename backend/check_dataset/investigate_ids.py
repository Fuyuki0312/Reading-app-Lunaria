from datasets import load_dataset
from pprint import pprint

catalog = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_catalog",
    split="train"
)

count = 0

for row in catalog:

    work_ids = row["goodreads_work_ids"].split(",")

    if len(work_ids) > 1:
        pprint(row)
        count += 1

    if count == 5:
        break