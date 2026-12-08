class Plant:
    def __init__(self, name: str, height: float, age: int  )-> None:
        self.name = name
        self.height = height
        self.age = age
    
    growth_rate = 0.8

    def grow(self):
        self.height += self.growth_rate
        self.age += 1

    def print_plant(self):
        print(f"{self.name.capitalize()}: {round(self.height, 1)}cm, {self.age} days old")


rose = Plant("rose", float(25), 30)
print("=== Garden Plant Growth ===")
rose.print_plant()

for i in range(7):
    rose.grow()
    print(f"=== Day {i + 1} ===")
    rose.print_plant()

print(f"Growth this week: {round(rose.height - float(25), 1)}cm")
