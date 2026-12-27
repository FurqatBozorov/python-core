def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            10 / 0
        case 2:
            open("/non/existent/file")
        case 3:
            "hello" + 10
        case _:
            return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for num in range(5):
        print(f"Testing operation {num}...")

        try:
            garden_operations(num)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
