import json
from pathlib import Path

# File Python này nằm trong backend/check_dataset/.
books_folder = Path(__file__).resolve().parent.parent / "dataset" / "books"
input_file = books_folder / "remark_languages.jsonl"
output_folder = books_folder / "language_scores"
output_folder.mkdir(exist_ok=True)

with (
    input_file.open("r", encoding="utf-8") as source,
    (output_folder / "025.jsonl").open("w", encoding="utf-8") as file_025,
    (output_folder / "050.jsonl").open("w", encoding="utf-8") as file_050,
    (output_folder / "075.jsonl").open("w", encoding="utf-8") as file_075,
    (output_folder / "100.jsonl").open("w", encoding="utf-8") as file_100,
):
    for line in source:
        edition = json.loads(line)
        score = edition["score"]

        # Ghi nguyên dòng gốc để giữ tất cả thông tin của edition.
        if 0 <= score < 0.25:
            file_025.write(line)
        elif 0.25 <= score < 0.50:
            file_050.write(line)
        elif 0.50 <= score < 0.75:
            file_075.write(line)
        elif 0.75 <= score <= 1.00:
            file_100.write(line)
        else:
            raise ValueError(f"Score ngoài khoảng [0, 1]: {score}")
