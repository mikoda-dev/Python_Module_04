import sys
import typing


def ft_ancient_text() -> None:
    file: typing.IO[str] | None = None
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file {sys.argv[1]}")
    try:
        file = open(sys.argv[1], "r")
        data = file.read()
        print(f"---\n\n{data}\n\n---")
    except UnicodeDecodeError as e:
        print(f"Error reading file '{sys.argv[1]}': {e}")
        return
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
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
    new_file: str = input("Enter new file name (or empty): ")
    if not new_file:
        print("Not saving data.")
        return
    try:
        file = open(new_file, "w")
        file.write(new_data)
    except OSError as e:
        print(f"Error writing file '{new_file}': {e}")
    finally:
        if file is not None:
            try:
                file.close()
                print(f"Saving data to '{new_file}'")
            except OSError as e:
                print(f"Error closing file '{new_file}': {e}")


def main() -> None:
    ft_ancient_text()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nuser interrupt program using Ctrl + C")
    except Exception as e:
        print("undefined Error occur")
        print(f"{e.__class__.__name__}: {e}")
