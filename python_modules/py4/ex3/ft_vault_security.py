#!/usr/bin/env python3

# 0 == read, 1 == write
def secure_archive(
    f_name: str,
    action: int = 0,
    ctn: str = ""
) -> tuple[bool, str]:
    state = False
    if action == 0:
        try:
            with open(f_name, "r") as f:
                text = f.read()
            state = True
        except (OSError, UnicodeDecodeError) as e:
            text = f"{e}"
    elif action == 1:
        try:
            with open(f_name, "w") as f:
                f.write(ctn)
            text = "Content successfully written to file"
            state = True
        except OSError as e:
            text = f"{e}"
    else:
        text = "Invalid action"
    return (state, text)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    result = secure_archive("text1.txt")
    print(result)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive(
        "text2.txt",
        1,
        result[1]
        ))
