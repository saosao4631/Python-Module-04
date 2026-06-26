import sys
import typing


def write_hash_end(content: str) -> str:
    new_content = ""
    for line in content.splitlines():
        new_content += line + "#\n"
    return new_content


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        file: typing.IO[str] = open(filename, "r")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return
    else:
        content = file.read()
        print("---\n")
        print(content)
        print("---")
        file.close()
        print(f"File '{filename}' closed.")

    print("\nTransform data:")

    new_content = write_hash_end(content)

    print("---\n")
    print(new_content)
    print("---")

    new_filename = input("Enter new file name (or empty): ")

    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")

    try:
        new_file: typing.IO[str] = open(new_filename, "w")
        new_file.write(new_content)
        new_file.close()
    except OSError as e:
        print(f"Error opening file '{new_filename}': {e}")
        print("Data not saved.")
        return

    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
