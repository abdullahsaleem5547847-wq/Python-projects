# Task class zoo
from abc import ABC, abstractmethod
import random

# abstraction

class animal(ABC):
    zoo_name="our zoo"

    def __init__(self,name,species):
        self.name=name
        self.species=species

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def eat(self):
        pass


# inheritence

class lion(animal):
    def make_sound(self):
        print("roar")

    def eat(self):
        print(f"{self.name}eats a large pice of meat")

lion1=lion("leo","abc")
lion1.favorate_toy="big red ball"

print("lion name:",lion1.name)
print("lion species:",lion1.species)
print("favorate toy:",lion1.favorate_toy)


class monkey(animal):
    def make_sound(self):
        print("ohh ooh ah ah")

    def eat(self):
        print(f"{self.name} eats a banana")

monkey1=monkey("mano","abc")

print("monkey name:",monkey1.name)
print("monkey species:",monkey1.species)

class zookeeper:

    def __init__(self,name):
        self.name=name
        self._employee_id=random.randint(10000,90000)
        self.__salary=46000

keeper=zookeeper("ali")
print("zookeeper:", keeper.name)
print("employee id:", keeper._employee_id)

try:
    print(keeper._zookeeper_salary)

except AttributeError:
    print("private salery cannot be accessed directly")

    print("private salary using name mangling:")
    print(keeper._zookeeper__salery)
        