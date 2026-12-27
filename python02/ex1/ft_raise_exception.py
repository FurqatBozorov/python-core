def input_temperature(temp_str: str) -> int:
    temp_num = int(temp_str)

    if temp_num < 0:
        raise ValueError(
            f"{temp_num}°C is too cold for plants (min 0°C)"
        )
    elif temp_num > 40:
        raise ValueError(
            f"{temp_num}°C is too hot for plants (max 40°C)"
        )

    return temp_num


def test_temperature() -> None:
    test_cases = ["25", "abc", "100", "-50"]

    print("=== Garden Temperature Checker ===\n")

    for test_case in test_cases:
        print(f"Input data is '{test_case}'")

        try:
            current_temp = input_temperature(test_case)
            print(f"Temperature is now {current_temp}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")

        print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
