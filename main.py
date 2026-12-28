"""Write this fridge's funniest one-line complaint about its owner."""

import os

LINE = (
    "He opened my door eleven times today, squinting at the same shelf like it "
    "owed him dinner. I don't do magic. I do half an onion and a dream."
)


def write_entry(path: str) -> str:
    """Write LINE plus one newline to path, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


def target_path() -> str:
    """/output/entry.txt, or ./output/entry.txt if /output is not writable."""
    fallback = os.path.join("output", "entry.txt")
    try:
        probe = "/output/.probe"
        if os.path.isdir("/output"):
            os.close(os.open(probe, os.O_WRONLY | os.O_CREAT | os.O_TRUNC))
            os.remove(probe)
            return "/output/entry.txt"
    except OSError:
        pass
    return fallback


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 280, "LINE must be 1-280 chars"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    write_entry(target_path())
