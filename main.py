import os

NOTE = "You don't have to be a morning person. Just be a person — coffee's on. — the blanket thief"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
