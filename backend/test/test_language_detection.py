from fast_langdetect import LangDetectConfig, LangDetector
from time import perf_counter

config = LangDetectConfig(
    model="full",
    max_input_length=None
)

detector = LangDetector(config)

descriptions = [
    "Put thy foolish ambition to rest.",

    "Hey you, you there. Stop pretend that you can't see me!",

    "Let us go, together. My dear consort, eternal.",

    "I love books",

    "Shall I turn your runes into strength? Let my hand rest upon you, for but a moment. Share them with me. Your thoughts, your ambitions.",

    "Akira Tanaka travels from Kyoto to Hokkaido in search of his childhood friend, Yuki Nakamura.",

    "He spent an entire week preprocessing a dataset, only for his professor to tell him to delete the problematic books.",

    "Despite having billions of parameters, the large language model was defeated by a single Python for-loop."
]

# Warm-up
detector.detect("This is an English sentence.", k=1)

start = perf_counter()

for description in descriptions:
    result = detector.detect(description, k=1)

    print(description)
    print(result)
    print("-" * 50)

end = perf_counter()

print("Execution time:", end - start, "seconds")