"""
__slots__ is a class attribute in Python that fixes an instance's allowed
attribute names and skips creating a per-instance __dict__ and __weakref__.
Instead of storing attributes in a growable hash table on every object, CPython
reserves a fixed set of pointer slots directly inside the instance's memory
layout and generates descriptors on the class for each name.
"""

from pympler.asizeof import asizeof


class Person:
    __slots__ = ["name", "age"]

    def __init__(self, name, age):
        self.name = name
        self.age = age


class RegularPerson:
    def __init__(self, name, age):
        self.name = name
        self.age = age


if __name__ == "__main__":
    Alice = Person("Alice", 30)
    regular_alice = RegularPerson("Alice", 30)

    print(Alice.name)
    print(Alice.age)
    print(f"Person with __slots__: {asizeof(Alice)} bytes")
    print(f"RegularPerson: {asizeof(regular_alice)} bytes")
