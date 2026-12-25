"""tinycli: count lines and words in text files."""
import argparse
import sys


def count(path: str):
    with open(path, encoding="utf-8", errors="ignore") as fh:
        lines = fh.readlines()
    words = sum(len(line.split()) for line in lines)
    return len(lines), words


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="tinycli")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args(argv)
    for path in args.files:
        lines, words = count(path)
        print(f"{path}: {lines} lines, {words} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
