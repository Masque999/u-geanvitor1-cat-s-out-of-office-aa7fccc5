import os

LINE = (
    "Out of office: my human is on vacation, so I'm in charge now. "
    "For urgent matters, shake the treat jar; for everything else, "
    "admire the warm, permanent dent I'm making in their sofa."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert 1 <= len(written.strip()) <= 200


if __name__ == "__main__":
    main()
