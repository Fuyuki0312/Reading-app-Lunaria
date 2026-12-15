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

from datasets import load_dataset
from pprint import pprint
requests = load_dataset(
    "XINLI1997/ReMaRk-data",
    "books_requests",
    split="train"
)

print("Total requests:", len(requests))

train_count = 0
validation_count = 0
test_count = 0

for row in requests:

    if row["split"] == "train":
        train_count += 1

    elif row["split"] == "validation":
        validation_count += 1

    elif row["split"] == "test":
        test_count += 1

print("Train:", train_count)
print("Validation:", validation_count)
print("Test:", test_count)

pprint(requests[0])