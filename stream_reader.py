"""
Generator-based file reader for streaming large files (e.g. 1GB+)
without loading the whole file into memory.

Usage:
    python stream_reader.py path/to/bigfile.txt
"""

import sys
from pathlib import Path


def read_in_chunks(file_path: str, chunk_size: int = 1024 * 1024):
    """
    Generator that yields a file's contents in fixed-size byte chunks.

    Args:
        file_path: Path to the file to read.
        chunk_size: Number of bytes to read per iteration (default 1 MB).

    Yields:
        bytes: The next chunk of the file.
    """
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            yield chunk


def read_lines(file_path: str, encoding: str = "utf-8"):
    """
    Generator that yields a text file's contents one line at a time,
    without loading the whole file into memory. Python's file objects
    are already lazy iterators, so this simply wraps that behavior
    explicitly for clarity and reuse.

    Args:
        file_path: Path to the file to read.
        encoding: Text encoding to use.

    Yields:
        str: The next line of the file (including the trailing newline).
    """
    with open(file_path, "r", encoding=encoding) as f:
        for line in f:
            yield line


def count_bytes_and_lines(file_path: str, chunk_size: int = 1024 * 1024):
    """
    Example consumer: streams the file to count total bytes and lines
    without ever holding the full file in memory.
    """
    total_bytes = 0
    total_lines = 0

    for chunk in read_in_chunks(file_path, chunk_size):
        total_bytes += len(chunk)
        total_lines += chunk.count(b"\n")

    return total_bytes, total_lines


def main():
    if len(sys.argv) < 2:
        print("Usage: python stream_reader.py <path_to_file>")
        sys.exit(1)

    file_path = sys.argv[1]

    if not Path(file_path).exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    print(f"Streaming: {file_path}")
    total_bytes, total_lines = count_bytes_and_lines(file_path)

    print(f"Total size:  {total_bytes:,} bytes ({total_bytes / (1024**3):.2f} GB)")
    print(f"Total lines: {total_lines:,}")


if __name__ == "__main__":
    main()
