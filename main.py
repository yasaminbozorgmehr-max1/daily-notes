"""Question 2: Daily notes - save with write() and read with readline()."""

FILENAME = "notes.txt"
NOTES = [
    "Today I studied Python classes.",
    "I practiced file handling with write() and readline().",
    "Tomorrow I will review exception handling.",
]


def save_notes():
    """Part A: Create notes.txt and save three notes, each on a separate line."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        for note in NOTES:
            file.write(note + "\n")


def show_notes():
    """Part B: Open notes.txt again and print every line with its number."""
    with open(FILENAME, "r", encoding="utf-8") as file:
        number = 1
        while True:
            line = file.readline()
            if not line:
                break
            print(f"{number}. {line.strip()}")
            number += 1


def main():
    try:
        save_notes()
        print("Notes saved successfully.\n")
        print("--- Daily Notes ---")
        show_notes()
    except FileNotFoundError:
        print("Error: The notes file was not found.")
    except PermissionError:
        print("Error: Permission denied. You cannot access this file.")
    except OSError as e:
        print(f"Error: A file error occurred: {e}")


if __name__ == "__main__":
    main()
