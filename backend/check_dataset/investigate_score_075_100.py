import json
import random
from pathlib import Path

backend = Path(__file__).resolve().parent.parent
folder = backend / "dataset" / "books" / "language_scores"
input_file = folder / "100.jsonl"
output_file = folder / "scored_100_samples_1.json"

# Mỗi dòng là một edition. Chọn 200 dòng khác nhau.
with input_file.open("r", encoding="utf-8") as source:
    lines = source.readlines()

selected_lines = random.sample(lines, 200)
samples = []

for line in selected_lines:
    edition = json.loads(line)

    del edition["work_id"]
    del edition["book_id"]
    del edition["language_code"]
    del edition["characters"]

    # Tách từ theo khoảng trắng và giữ tối đa 10 từ đầu tiên.
    words = edition["description"].split()
    edition["description"] = " ".join(words[:10])

    samples.append(edition)

# Lưu cả danh sách vào một file JSON để dễ đọc.
with output_file.open("w", encoding="utf-8") as output:
    json.dump(samples, output, ensure_ascii=False, indent=4)
