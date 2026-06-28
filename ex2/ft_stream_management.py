import sys
import typing


def read_file(filename: str) -> str:
    file: typing.IO[str] = open(filename, "r")
    content = file.read()
    file.close()
    return content


def write_hash_end(content: str) -> str:
    new_content = ""
    for line in content.splitlines():
        new_content += line + "#\n"
    return new_content


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        content = read_file(filename)
    except OSError as e:
        sys.stdout.flush()
        print(
            f"[STDERR] Error opening file '{filename}': {e}", file=sys.stderr
        )
        return
    else:
        print("---\n")
        print(content)
        print("---")
        print(f"File '{filename}' closed.")
    print("\nTransform data:")
    new_content = write_hash_end(content)
    print("---\n")
    print(new_content)
    print("---")

    print("Enter new file name (or empty): ", end="", flush=True)
    new_filename = sys.stdin.readline().rstrip("\n")

    if new_filename == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_filename}'")

    try:
        new_file: typing.IO[str] = open(new_filename, "w")
        new_file.write(new_content)
        new_file.close()
    except OSError as e:
        sys.stdout.flush()
        print(
            f"[STDERR] Error opening file '{new_filename}': {e}",
            file=sys.stderr,
            )
        print("Data not saved.")
        return
    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
