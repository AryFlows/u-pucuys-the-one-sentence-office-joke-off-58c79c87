import os

JOKE = "Our new AI note-taker summarized a 90-minute meeting as 'nothing was decided,' making it the most honest employee in the company."

assert 1 <= len(JOKE) <= 199, "entry must be 1-199 characters"
assert JOKE.endswith(".") and JOKE.count(".") == 1, "entry must be one sentence"
assert JOKE.strip(), "entry must not be only whitespace"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
