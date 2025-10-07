#!/usr/bin/env python3
import sys
import os

def count_lines(file_path):
    """Count lines in a file."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = sum(1 for _ in f)
        return lines
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: lc.py <file1> [file2] [file3] ...")
        sys.exit(1)

    total_lines = 0
    files_processed = 0

    for file_path in sys.argv[1:]:
        if not os.path.isfile(file_path):
            print(f"Skipping '{file_path}': Not a file")
            continue

        lines = count_lines(file_path)
        if lines is not None:
            print(f"{lines:8d}  {file_path}")
            total_lines += lines
            files_processed += 1

    if files_processed > 1:
        print(f"{total_lines:8d}  total")

if __name__ == "__main__":
    main()
