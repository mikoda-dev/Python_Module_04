def secure_archive(
    file_name: str, op_mode: str = "r", content: str = ""
) -> tuple[bool, str]:
    tuple_bool: bool
    tuple_str: str
    if op_mode not in ["r", "w"]:
        tuple_bool = False
        tuple_str = f"invalid mode: '{op_mode}'"
        return (tuple_bool, tuple_str)
    try:
        with open(file_name, op_mode) as file:
            if op_mode == "r":
                tuple_str = file.read()
            elif op_mode == "w":
                file.write(content)
                tuple_str = content
    except (OSError, UnicodeDecodeError, ValueError) as e:
        tuple_bool = False
        tuple_str = str(e)
    else:
        tuple_bool = True
    return (tuple_bool, tuple_str)


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "r"))
    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow", "r"))
    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("ancient_fragment.txt", "r"))
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive(
        "hogehoge.txt", "w", "Content successfully written to file"
        ))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nuser interrupt program using Ctrl + C")
    except Exception as e:
        print("undefined Error occur")
        print(f"{e.__class__.__name__}: {e}")
