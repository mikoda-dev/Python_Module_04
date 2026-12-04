import sys
import typing


def ft_archive_creation():
    pass


def main() -> None:
    ft_archive_creation()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nuser interrupt program using Ctrl + C")
    except Exception as e:
        print("undefined Error occur")
        print(f"{e.__class__.__name__}: {e}")
