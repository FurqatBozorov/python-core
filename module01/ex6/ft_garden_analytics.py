
class Plant:
    class Statistics:
        def __init__(self, plant: "Plant") -> None:
            self._plant = plant
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def record_growth(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(f"[statistics for {self._plant.name}]")
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, "
                f"{self._show_count} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self.growth_rate = 0.8
        self._height = 0.0
        self._age_days = 0
        self._stat = self.Statistics(self)

        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = height

        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age_days = age

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height:.1f}cm")

    def get_age(self) -> int:
        return self._age_days

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age_days = age
            print(f"Age updated: {age} days")

    def grow(self, amount: float | None = None) -> None:
        if amount is None:
            amount = self.growth_rate

        self._height += amount
        self._stat.record_growth()

    def age(self, days: int = 1) -> None:
        self._age_days += days
        self._stat.record_age()

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{self._height:.1f}cm, "
            f"{self._age_days} days old"
        )
        self._stat.record_show()

    def show_statistics(self) -> None:
        self._stat.display()


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")

        if self.is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self, seeds: int = 42) -> None:
        super().bloom()
        self.seeds = seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self, plant: "Plant") -> None:
            super().__init__(plant)
            self._shade_count = 0

        def record_shade(self) -> None:
            self._shade_count += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade_count} shade")

    _stat: Statistics

    def __init__(
        self, name: str, height: float, age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = 0.0

        if trunk_diameter < 0:
            print("Error: trunk diameter can't be negative")
        else:
            self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._stat.record_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        harvest_season: str,
        nutritional_value: float = 0.0
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

        if nutritional_value < 0:
            print("Error: nutritional value can't be negative")
        else:
            self.nutritional_value = nutritional_value

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += days

    def grow_and_age(
        self, grow_days: int, height_grow_per_day: float,
        nutrition_per_day: int
    ) -> None:
        if (grow_days < 0 or height_grow_per_day < 0
                or nutrition_per_day < 0):
            print("Error: growth parameters can't be negative")
            return

        self.growth_rate = height_grow_per_day

        for _ in range(grow_days):
            self.age()
            self.grow()
            self.nutritional_value += nutrition_per_day - 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:g}")


def display_statistics(plant: Plant) -> None:
    plant.show_statistics()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")
    print()

    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    display_statistics(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    display_statistics(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_statistics(oak)
    print()

    print("=== Seed")
    seed = Seed("sunflower", 80.0, 45, "yellow")
    seed.show()

    print("[make sunflower grow, age and bloom]")
    seed.grow(30.0)
    seed.age(20)
    seed.bloom(42)
    seed.show()
    display_statistics(seed)
    print()

    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_statistics(unknown)


if __name__ == "__main__":
    main()
