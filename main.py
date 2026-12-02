import sys
import os

LINE = "Tidak: rumus air sama, tapi air keran hafal pipa, air mata hafal orangnya, air laut hafal garamnya."


def main():
    line = LINE
    if "\n" in line or "\r" in line:
        print("Invalid: line must be a single line without newline.")
        sys.exit(1)
    if not (1 <= len(line) <= 140):
        print(f"Invalid: line length {len(line)} is outside 1-140 characters.")
        sys.exit(1)
    if line.strip() == "":
        print("Invalid: line must not be only whitespace.")
        sys.exit(1)
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"Invalid: line is not UTF-8 encodable: {exc}")
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    print(len(line))


if __name__ == "__main__":
    main()
