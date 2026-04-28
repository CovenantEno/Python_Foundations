class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

s1 = student("Alice", 20)
s1.display()
s2 = student("Bob", 22)
s2.display()