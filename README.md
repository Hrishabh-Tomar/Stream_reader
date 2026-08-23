# Stream Reader

A tiny, dependency-free Python tool for reading massive files (1GB, 10GB, or bigger) **without loading them into memory**, using generators.

Instead of doing `data = file.read()` — which pulls the entire file into RAM — this tool reads the file in small pieces (chunks or lines) one at a time, processes each piece, and discards it before moving to the next. Memory usage stays flat no matter how large the file is.

## Why this exists

Loading a 1GB+ file directly into memory can:
- Crash your script on machines with limited RAM
- Slow everything down due to swapping
- Make it impossible to process files larger than your available memory

Generators solve this by giving you a lazy iterator: each `next()` call reads and returns just the next chunk/line, so only one piece of the file is ever in memory at a time.

## Files

| File | Purpose |
|---|---|
| `stream_reader.py` | The core tool — generator-based functions to stream a file in chunks or line-by-line, plus a CLI that reports total size and line count. |
| `generate_test_file.py` | Utility to create a test file of any size (e.g. 1GB) filled with sample text, for testing `stream_reader.py`. |
| `sample_test_file.txt` | A small (~5MB) ready-to-use sample file for a quick test run. |

## Requirements

- Python 3.7+
- No external dependencies (standard library only)

## Usage

### 1. Stream and analyze a file

```bash
python stream_reader.py path/to/yourfile.txt
```

This streams the file and prints its total size and line count:

```
Streaming: yourfile.txt
Total size:  1,073,741,824 bytes (1.00 GB)
Total lines: 14,285,715
```

### 2. Generate a test file (optional)

If you don't have a large file handy, generate one:

```bash
python generate_test_file.py bigfile.txt 1024
```

This creates a 1024MB (1GB) file named `bigfile.txt`. The second argument is the target size in MB (defaults to 1024 if omitted).

Then run the reader on it:

```bash
python stream_reader.py bigfile.txt
```

### 3. Use the generators in your own code

Import and reuse the generator functions directly for custom processing:

```python
from stream_reader import read_in_chunks, read_lines

# Process a binary/large file in fixed-size byte chunks
for chunk in read_in_chunks("bigfile.bin", chunk_size=1024 * 1024):
    process(chunk)

# Process a text file line by line
for line in read_lines("bigfile.txt"):
    process(line)
```

## How it works

- **`read_in_chunks(file_path, chunk_size)`** — opens the file in binary mode and `yield`s fixed-size byte chunks (default 1MB) until EOF.
- **`read_lines(file_path, encoding)`** — opens the file in text mode and `yield`s one line at a time, relying on Python's built-in lazy file iteration.
- **`count_bytes_and_lines(file_path, chunk_size)`** — example consumer that streams through `read_in_chunks` to tally total bytes and newline-delimited lines without ever holding the full file in memory.

Because each function uses `yield`, none of them read the whole file upfront — execution pauses after each chunk/line until the caller asks for the next one.

## Verifying low memory usage

While `stream_reader.py` is running on a large file, check memory usage in your OS task manager:
- **Windows:** Task Manager → Details tab → find `python.exe`
- **macOS/Linux:** Activity Monitor, or `top`/`htop` in a terminal

Memory should stay in the low tens of MB range regardless of the input file's size.

## License

Feel free to use, modify, and distribute this however you'd like.
