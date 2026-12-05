def secure_archive() -> tuple[bool, str]:
    tmp_tuple: tuple[bool, str] = (True, "hoge")
    return tmp_tuple


def ft_vault_security() -> None:
    pass


def main() -> None:
    ft_vault_security()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nuser interrupt program using Ctrl + C")
    except Exception as e:
        print("undefined Error occur")
        print(f"{e.__class__.__name__}: {e}")
