# File Integrity Checker

A small beginner-friendly Python project that uses **SHA-256 hashing** to check whether a file has changed since its original hash was saved.

## What does it do?

1. **Save a reference hash:** Select a file. The program calculates its SHA-256 hash and saves it in `file_hashes.json`.
2. **Verify a file:** Select the same file later. The program calculates its hash again and compares it with the saved hash.
3. **Show the result:** It reports whether the file matches the saved reference hash or whether a change was detected.

## What is SHA-256?

SHA-256 is a hashing method. It turns file contents into a fixed-length string of characters. When the file contents change, its hash will normally be different. This project uses that difference to help identify file changes.

## Requirements

- Python 3 (no extra packages required)

The project uses Python's built-in `hashlib`, `json`, and `pathlib` modules.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py` instead.

## How to try it

1. Create a small text file, for example `sample.txt`.
2. Run the program and choose **1. Save a file's original hash**.
3. Enter the path to `sample.txt`.
4. Choose **2. Verify a file** and enter the same path. It should report that no change was detected.
5. Edit and save `sample.txt`.
6. Verify it again. The program should report that a change was detected.

The program creates `file_hashes.json` automatically when you save the first hash. Keep this file safe: it contains the reference hashes used for later comparisons.

## Project files

```text
file-integrity-checker/
├── main.py
├── README.md
└── .gitignore
```

## What I learned

- What file hashing is and why it is useful.
- How to use SHA-256 with Python's `hashlib` module.
- How to read files and work with file paths.
- How to save and load simple data using JSON.
- How to compare values to check for changes.

## Limitations

This is a learning project, not a complete security product. It can detect a difference from a saved hash, but it cannot prove who changed a file or when it changed. If someone can edit both the file and the saved hash database, they could hide the change. Store a trusted copy of the hash database separately for stronger protection.

## Future improvements

- Add an option to list files already saved in the database.
- Allow checking multiple files at once.
- Add a simple graphical interface.

---

**Created as a beginner Python and cybersecurity learning project.**
