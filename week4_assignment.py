# week4_assignment.py
# Week 4: File Handling & Exception Handling
# Reads a text file and writes a modified version with line numbers and UPPERCASE.

from pathlib import Path
import sys

def transform_lines(lines):
    """Return a list of transformed lines: numbered and uppercased."""
    out = []
    for i, line in enumerate(lines, start=1):
        out.append(f"{i}: {line.rstrip().upper()}\n")
    return out

def main():
    filename = input("Enter the path to a text file: ").strip()
    path = Path(filename)

    # --- Read with error handling ---
    try:
        with path.open("r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Error: File not found. Check the name/path and try again.")
        sys.exit(1)
    except PermissionError:
        print("Error: Permission denied. You don't have rights to read this file.")
        sys.exit(1)
    except IsADirectoryError:
        print("Error: That is a directory, not a file. Provide a file path.")
        sys.exit(1)
    except OSError as e:
        print(f"Error: Could not read the file. Details: {e}")
        sys.exit(1)

    # --- Transform ---
    modified = transform_lines(lines)

    # --- Write with error handling ---
    new_name = path.stem + "_modified" + path.suffix
    new_path = path.with_name(new_name)
    try:
        with new_path.open("w", encoding="utf-8") as out:
            out.writelines(modified)
    except PermissionError:
        print("Error: Permission denied. Cannot write the output file here.")
        sys.exit(1)
    except OSError as e:
        print(f"Error: Could not write the output file. Details: {e}")
        sys.exit(1)

    # --- Report ---
    total_chars = sum(len(l) for l in lines)
    print("Success!\n"
          f"Original file : {path.resolve()}\n"
          f"New file      : {new_path.resolve()}\n"
          f"Lines         : {len(lines)}\n"
          f"Characters    : {total_chars}")

if __name__ == "__main__":
    main()
