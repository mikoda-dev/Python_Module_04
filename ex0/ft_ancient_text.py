import sys
import typing


def ft_ancient_text() -> None:
    file: typing.IO[str]
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file {sys.argv[1]}")
    try:
        file = open(sys.argv[1], "r")
        print(f"---\n\n{file.read()}\n\n---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.")
    except IsADirectoryError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
    except UnicodeDecodeError as e:
        print(f"Error reading file '{sys.argv[1]}': {e}")
        file.close()
    except FileNotFoundError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
    except PermissionError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")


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
