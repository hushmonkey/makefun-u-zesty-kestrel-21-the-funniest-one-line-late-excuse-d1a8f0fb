import os

ENTRY = "The bus driver looked me dead in the eyes, said 'not today,' and drove off with only my dignity on board."
LINE = ENTRY
TAG = "late-excuse"


def main():
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert LINE == ENTRY and TAG
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
