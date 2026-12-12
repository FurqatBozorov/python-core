class Plant:
    growth_rate = 0.8

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height += self.growth_rate
        self.age += 1

    def show(self) -> None:
        print(
            f"Created: {self.name.capitalize()}: "
            f"{round(self.height, 1)}cm, "
            f"{self.age} days old"
        )


def main() -> None:
    plant_list = [
        {"name": "rose", "height": 25.0, "age": 30},
        {"name": "oak", "height": 200.0, "age": 365},
        {"name": "cactus", "height": 5.0, "age": 90},
        {"name": "sunflower", "height": 80.0, "age": 45},
        {"name": "fern", "height": 15.0, "age": 120},
    ]

    print("=== Plant Factory Output ===")

    for plant in plant_list:
        p = Plant(plant["name"], plant["height"], plant["age"])
        p.show()


if __name__ == "__main__":
    main()
