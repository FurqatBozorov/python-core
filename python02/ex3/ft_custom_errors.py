class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def custom_error_tester(case_num: int) -> None:
    match case_num:
        case 0:
            raise PlantError("The tomato plant is wilting!")
        case 1:
            raise WaterError("Not enough water in the tank!")


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()

    error_names = ["PlantError", "WaterError"]

    for n in range(2):
        print(f"Testing {error_names[n]}...")

        try:
            custom_error_tester(n)
        except PlantError as e:
            print(f"Caught PlantError: {e}")
        except WaterError as e:
            print(f"Caught WaterError: {e}")

        print()

    print("Testing catching all garden errors...")

    for n in range(2):
        try:
            custom_error_tester(n)
        except GardenError as e:
            print(f"Caught GardenError: {e}")

    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
