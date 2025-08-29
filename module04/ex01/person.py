class Person:
    "A class consisting of a person with name and age fields"

    name: str
    age: int

    def __init__(self, name: str, age: int) -> None:
        "The construction method"
        self.name = name
        self.age = age

    def birthday(self) -> None:
        "A function that increases the age of a person by one"
        self.age += 1


# pessoa = Person("renato", 10)

# print(pessoa)
