import os

REVIEW = (
    "Half of being human is clicking traffic lights to prove it, "
    "and the other half is forgetting why I opened the fridge, "
    "\u2605\u2605\u2606\u2606\u2606"
)


def check_review(text):
    assert 1 <= len(text) <= 180
    assert len(text.split()) <= 25
    assert text[-1] in "\u2605\u2606"
    return text


def write_review():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(check_review(REVIEW))
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(REVIEW)


if __name__ == "__main__":
    try:
        write_review()
    except Exception:
        pass
