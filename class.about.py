"""CLASS
(1) WHAT IS CLASS?
(2) Ordinary vs static Properties
(3) Special Methods
"""

print("&&&& WHAT IS CLASS? &&&&")
# Class is a blueprint for creating objects!
# structure > state, constructor, method


class person:
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do!")

    def say_age(self):
        print(f"{self.name} says: I am {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property is executed!")


person1 = person("MIKE", 21)
person2 = person("BEN", 23)
person3 = person("JUSTIN", 25)

# ordinary state : bular object bilan yashaydi
print("person1.name:", person1.name)

# ordinary method
person1.introduce()
person2.say_age()

print("&&&& Ordinary vs static Properties &&&&")
# static state: bular class bilan yashaydi
new_message = person.message
print("new_message:", new_message)

# static method
person.explain()


print("&&&& Special Methods &&&&")
# Python's most common special methods are:
# __init__(), __str__(), __repr__(), __len__(), __getitem__(), __setitem__(), __delitem__(), __iter__(), __next__(), __contains__(), __call__(), __eq__(), __ne__(), __lt__(), __gt__(), __le__(), __ge__()


class Car:
    # state
    description = "This Class Makes Cars"

    # constructor
    def __new__(cls, *args):
        print("* __new__ *")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"The {self.name} engine is started!")

    def stop_engine(self):
        print(f"The {self.name} engine is stopped!")

    def __str__(self):
        return f"The Car: {self.name} was produced in {self.year} year!"

    def __call__(self):
        print("Object Called as Function!")
        return True


my_car = Car("BMW", 1995)
my_car.start_engine()
my_car.stop_engine()

print("----")
your_car = Car("MERCEDES", 2000)
print(your_car)
your_car()  # CALL
