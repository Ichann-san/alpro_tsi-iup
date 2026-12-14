class Cat:
    def __init__(self, name, fish_scales):
        self.name = name
        self.fish_scales = fish_scales

    def describe(self):
        return f"Fish scale count for {self.name} = {self.fish_scales}"


if __name__ == "__main__":
    name = input()
    fish_scales = int(input())
    cat = Cat(name, fish_scales)
    print(cat.describe())
