"""It Works on My Machine: One Line Excuse: one line, at most 200 characters.

Drafting notes: the confession has to name the exact differences —
undocumented env, warm cache, timezone — because every developer has
shipped on exactly those three superstitions.
"""

import os

LINE = 'It works on my machine because mine has the undocumented .env, three cached miracles, and a timezone where 2 a.m. never happened; production had none of my superstitions.'


def write_entry() -> None:
    assert 1 <= len(LINE) <= 200, "the line must fit the gate"
    assert "\n" not in LINE, "brief: one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: a complete sentence, full stop included"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
