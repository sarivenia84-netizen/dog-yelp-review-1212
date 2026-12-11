"""make.fun competition entry u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde"""
import os

ENTRY_LINE = "Management reheats the same coffee four times before noon and has never once dropped it. The kitchen is a fraud. I stay for the toast crusts."

def write_entry(output_dir=None):
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    # Read back and verify exact match
    with open(entry_path, "rb") as f:
        written = f.read()
    expected = ENTRY_LINE.encode("utf-8") + b"\n"
    if written != expected:
        raise ValueError(
            f"Entry mismatch! Written {len(written)} bytes, expected {len(expected)} bytes."
        )
    return entry_path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()