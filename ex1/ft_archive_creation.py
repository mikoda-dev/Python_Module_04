import sys
import typing


def ft_ancient_text() -> None:
    file: typing.IO[str] | None = None
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file {sys.argv[1]}")
    try:
        file = open(sys.argv[1], "r")
        print(f"---\n\n{file.read()}\n\n---")
    except UnicodeDecodeError as e:
        print(f"Error reading file '{sys.argv[1]}': {e}")
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
    finally:
        if file is not None:
            file.close()
            print(f"File '{sys.argv[1]}' closed.")


def ft_archive_creation(file: typing.IO[str]) -> None:
    pass


def main() -> None:
    ft_ancient_text()
    ft_archive_creation()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nuser interrupt program using Ctrl + C")
    except Exception as e:
        print("undefined Error occur")
        print(f"{e.__class__.__name__}: {e}")
