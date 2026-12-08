import os as _os

PARTS = [
    "I renamed all 4,312 variables to data2 because ",
    "'data' was already taken \u2014 by a variable named data. ",
    "The refactor took 11 seconds and Dave approved it ",
    "without reading a line.",
]
TEXT = "".join(PARTS)
MAX_LEN = 200

OUT = "/output/entry.txt"


def build():
    return TEXT


def run():
    _os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(build())
    assert open(OUT, encoding="utf-8").read() == TEXT


run()
