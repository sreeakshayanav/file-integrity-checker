"""A beginner-friendly file integrity checker using SHA-256."""

import hashlib
import json
from pathlib import Path

# The hash records are saved in this JSON file beside main.py.
DATABASE_FILE = Path(__file__).resolve().parent / "file_hashes.json"


def calculate_sha256(file_path):
    """Read a file and return its SHA-256 hash."""
    sha256 = hashlib.sha256()

    # Read the file in small pieces instead of loading the whole file at once.
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    return sha256.hexdigest()


def load_hashes():
    """Load previously saved hashes from the JSON database."""
    if not DATABASE_FILE.exists():
        return {}

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("The hash database has an unexpected format.")
            return None

        return data
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read the hash database: {error}")
        return None


def save_hashes(hashes):
    """Save hashes to the JSON database."""
    try:
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(hashes, file, indent=4)
        return True
    except OSError as error:
        print(f"Could not save the hash database: {error}")
        return False


def ask_for_file():
    """Ask the user for a file path and check that it exists."""
    entered_path = input("Enter the file path: ").strip().strip('"')
    file_path = Path(entered_path).expanduser()

    if not file_path.is_file():
        print("File not found. Please check the path and try again.")
        return None

    return file_path.resolve()


def add_file():
    """Save the current hash of a file as its reference hash."""
    file_path = ask_for_file()
    if file_path is None:
        return

    hashes = load_hashes()
    if hashes is None:
        return

    try:
        file_hash = calculate_sha256(file_path)
    except OSError as error:
        print(f"Could not read the file: {error}")
        return

    hashes[str(file_path)] = file_hash

    if save_hashes(hashes):
        print("\nOriginal hash saved successfully.")
        print(f"File: {file_path.name}")
        print(f"SHA-256: {file_hash}")
        print("You can now use the verification option to check for changes.")


def verify_file():
    """Compare a file's current hash with its saved reference hash."""
    file_path = ask_for_file()
    if file_path is None:
        return

    hashes = load_hashes()
    if hashes is None:
        return

    saved_hash = hashes.get(str(file_path))
    if saved_hash is None:
        print("No saved reference hash was found for this file.")
        print("Choose option 1 first to save its original hash.")
        return

    try:
        current_hash = calculate_sha256(file_path)
    except OSError as error:
        print(f"Could not read the file: {error}")
        return

    print(f"\nFile: {file_path.name}")
    if current_hash == saved_hash:
        print("RESULT: No change detected. The file matches its saved hash.")
    else:
        print("RESULT: Change detected. The file does not match its saved hash.")
        print("The file may have been modified since the reference hash was saved.")


def main():
    """Show the menu and run the selected action."""
    while True:
        print("\n===== FILE INTEGRITY CHECKER =====")
        print("1. Save a file's original hash")
        print("2. Verify a file")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_file()
        elif choice == "2":
            verify_file()
        elif choice == "3":
            print("Thank you for using the File Integrity Checker!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
