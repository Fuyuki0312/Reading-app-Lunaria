from datasets import load_dataset

dataset = load_dataset(
    "datht/sft-crs-reddit-books",
    split="test"
)

requests = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_requests",
    split="train"
)

responses = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_responses",
    split="train"
)

test_ids = set()

for row in requests:
    if row["split"] == "test":
        test_ids.add(row["request_id"])

test_responses = responses.filter(
    lambda row: row["request_id"] in test_ids
)

print("Datht records:", len(dataset))
print("ReMaRk test records:", len(test_responses))
print("Unique test requests:", len(test_ids))


# Checking index alignment -----------------------------------

index = 1450

datht_row = dataset[index]
remark_row = test_responses[index]

prompt = datht_row["prompt"][0]["content"]
description = prompt.split(
    "Here is the conversation: USER:", 1
)[1].strip()

print("FROM datht -------------------")
print("User description:", description)
print("Ground truth:", datht_row["groundtruth_with_release_year"])

print("\nFROM ReMaRk ------------------")
print("Request ID:", remark_row["request_id"])
print("Item IDs:", remark_row["item_ids"])
print("Comment IDs:", remark_row["comment_ids"])

print("Reddit post:")
print("https://www.reddit.com/comments/" + remark_row["request_id"])


