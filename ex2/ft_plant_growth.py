class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(self.name + ":", f"{round(self.height, 1)}cm" + ",", self.age, "days old")

    def grow(self, name, height, age):
        self.name = name
        self.height = height * 1.1
        self.age = age + 1

if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant = Plant("Rose", 25.0, 30)
    heightdayone: int
    heightlastday: int
    for i in range(1, 8):
        if (i == 1):
            heightdayone = plant.height

        plant.show()
        plant.grow(plant.name, plant.height, plant.age)
        print("=== Day",i , "===")
    plant.show()
    heightlastday = plant.height
    print("Growth this week: ", round(heightlastday - heightdayone, 1), "cm", sep="")