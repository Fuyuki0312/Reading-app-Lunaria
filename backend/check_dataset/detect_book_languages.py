"""Dò ngôn ngữ từng description. Không dịch, không loại theo score."""

import gzip
import json
from collections import Counter
from pathlib import Path
from time import perf_counter

from fast_langdetect import LangDetectConfig, LangDetector

FOLDER = Path(__file__).resolve().parent.parent / "dataset" / "books"
INPUT = FOLDER / "goodreads_books.json.gz"

# True = các edition thuộc catalog ReMaRk. False = toàn bộ Goodreads.
REMARK_ONLY = True


def load_work_ids():
    from datasets import load_dataset

    catalog = load_dataset("XINLI1997/ReMaRk-data", "books_catalog", split="train")
    work_ids = set()

    for row in catalog:
        for value in row["goodreads_work_ids"].split(","):
            if value.strip():
                work_ids.add(value.strip())

    return work_ids


def main():
    if not INPUT.is_file():
        raise FileNotFoundError(INPUT)

    if REMARK_ONLY:
        target_ids = load_work_ids()
        print("Target works:", len(target_ids))
        output = FOLDER / "remark_languages.jsonl"
    else:
        target_ids = None
        output = FOLDER / "goodreads_languages.jsonl"

    # Chỉ thay file kết quả cũ khi đã quét xong.
    temporary = output.with_suffix(".partial.jsonl")

    config = LangDetectConfig(model="full", max_input_length=None)
    detector = LangDetector(config)
    detector.detect("This is a warm-up sentence.", k=1)

    scanned = outside = empty = detected = 0

    languages = Counter()
    seen_works = set()
    described_works = set()
    english_works = set()
    model_seconds = 0.0
    start = perf_counter()

    with gzip.open(INPUT, "rt", encoding="utf-8") as source, \
         temporary.open("w", encoding="utf-8") as result:

        for line in source:
            scanned += 1
            if scanned % 50_000 == 0:
                print(f"Scanned {scanned:,} editions | Detected {detected:,}")

            book = json.loads(line)
            work_id = str(book.get("work_id") or "").strip()

            # 1. Chọn phạm vi, không lọc theo language_code của Goodreads.
            if target_ids is not None and work_id not in target_ids:
                outside += 1
                continue

            if work_id:
                seen_works.add(work_id)

            # 2. Bỏ qua edition thiếu description, vẫn xét các edition khác.
            description = (book.get("description") or "").strip()
            if not description:
                empty += 1
                continue

            # 3. Lấy dự đoán đứng đầu, kể cả khi score thấp.
            before = perf_counter()
            prediction = detector.detect(description, k=1)[0]
            model_seconds += perf_counter() - before

            lang = prediction["lang"]
            score = float(prediction["score"])

            # 4. Mỗi dòng JSONL ứng với một edition, kể cả khi trùng work_id.
            row = {
                "work_id": work_id,
                "book_id": book["book_id"],
                "title": book["title"],
                "language_code": book.get("language_code"),
                "lang": lang,
                "score": score,
                "characters": len(description),
                "description": description,
            }
            result.write(json.dumps(row, ensure_ascii=False) + "\n")

            # 5. Đếm edition và tác phẩm riêng biệt.
            detected += 1
            languages[lang] += 1
            if work_id:
                described_works.add(work_id)
                if lang == "en":
                    english_works.add(work_id)

            if detected <= 5:
                print("\n", row["title"], "| book_id", row["book_id"])
                print(description[:200])
                print("Goodreads:", repr(row["language_code"]), "| FastText:", prediction)

    # Mỗi dòng đầu vào phải thuộc đúng một trong ba nhóm.
    assert scanned == outside + empty + detected
    assert detected == sum(languages.values())
    temporary.replace(output)

    print("\nEDITIONS")
    print("Scanned:", scanned)
    print("Outside catalog:", outside)
    print("Empty description in scope:", empty)
    print("Saved predictions:", detected)
    print("Top 10 languages:", languages.most_common(10))

    print("\nWORKS (only non-empty work_id)")
    if target_ids is not None:
        print("Target works absent from file:", len(target_ids - seen_works))
    print("No description in any edition:", len(seen_works - described_works))
    print("With description:", len(described_works))
    print("At least one predicted English edition:", len(english_works))
    print("No predicted English edition among described works:",
          len(described_works - english_works))

    print("\nScan + detection + saving (s):", round(perf_counter() - start, 3))
    print("Detection only (s):", round(model_seconds, 3))
    if detected:
        print("Average detection (microseconds):", round(model_seconds * 1e6 / detected, 2))
    print("Saved to:", output)


if __name__ == "__main__":
    main()
