import sys
import typing


def ft_input(message: str) -> str:
    sys.stdout.write(message)
    sys.stdout.flush()
    input_str: str = sys.stdin.readline().rstrip("\n")
    return input_str


def ft_stream_management() -> None:
    file: typing.IO[str] | None = None
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file {sys.argv[1]}")
    try:
        file = open(sys.argv[1], "r")
        data = file.read()
        print(f"---\n\n{data}\n\n---")
    except UnicodeDecodeError as e:
        sys.stderr.write(f"[STDERR] Error reading file '{sys.argv[1]}': {e}\n")
        return
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}\n")
        return
    finally:
        if file is not None:
            file.close()
            print(f"File '{sys.argv[1]}' closed.")
    ft_archive_creation(data)


def ft_archive_creation(data: str) -> None:
    file: typing.IO[str] | None = None
    print("Transform data:")
    data_list: list[str] = data.split("\n")
    data_list = [line + "#" for line in data_list]
    new_data: str = "\n".join(data_list)
    print(f"---\n\n{new_data}\n\n---")
    new_file: str = ft_input("Enter new file name (or empty): ")
    if not new_file:
        print("Not saving data.")
        return
    try:
        print(f"Saving data to '{new_file}'")
        file = open(new_file, "w")
        try:
            file.write(new_data)
        finally:
            file.close()
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error saving file '{new_file}': {e}\n")
        sys.stderr.write("Data not saved.\n")
    else:
        print(f"Data saved in file '{new_file}'")


def main() -> None:
    ft_stream_management()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.stderr.write("\n[STDERR] user interrupt program using Ctrl + C\n")
    except Exception as e:
        sys.stderr.write("[STDERR] undefined Error occur\n")
        sys.stderr.write(f"[STDERR] {e.__class__.__name__}: {e}\n")
