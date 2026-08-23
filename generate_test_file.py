"""
Generates a test file of a given size, filled with sample text lines.
Use this to create a large file (e.g. 1GB) to test stream_reader.py with.

Usage:
    python generate_test_file.py output.txt 1024   # size in MB, default 1024 (1GB)
"""

import sys


def generate_file(output_path: str, size_mb: int = 1024):
    line = "The quick brown fox jumps over the lazy dog. Line number: {}\n"
    target_bytes = size_mb * 1024 * 1024
    written = 0
    i = 0

    with open(output_path, "w", encoding="utf-8") as f:
        while written < target_bytes:
            text = line.format(i)
            f.write(text)
            written += len(text.encode("utf-8"))
            i += 1

            if i % 500000 == 0:
                print(f"  ...{written / (1024**2):.0f} MB written")

    print(f"Done. Wrote {written / (1024**3):.2f} GB to {output_path}")


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "test_file.txt"
    size_mb = int(sys.argv[2]) if len(sys.argv) > 2 else 1024

    print(f"Generating {size_mb} MB file at: {output_path}")
    generate_file(output_path, size_mb)


if __name__ == "__main__":
    main()
