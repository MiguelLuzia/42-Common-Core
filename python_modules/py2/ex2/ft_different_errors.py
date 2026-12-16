#!/usr/bin/env python3

def garden_operations(operation_number):
    if (operation_number == 0):
        return (int("abc"))
    elif (operation_number == 1):
        return (1 / 0)
    elif (operation_number == 2):
        return (open("/non/existent/file", "r"))
    elif (operation_number == 3):
        return ("abc" + 12)
    else:
        return


def test_error_types():
    i = 0
    while (i <= 4):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError:
            print("Caught ValueError: invalid literal for int() "
                  "with base 10: 'abc'")
        except ZeroDivisionError:
            print("Caught ZeroDivisionError: division by zero")
        except FileNotFoundError:
            print("Caught FileNotFoundError: [Errno 2] "
                  "No such file or directory: '/non/existent/file'")
        except TypeError:
            print("Caught TypeError: can only concatenate "
                  "str (not \"int\") to str")
        i += 1

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
