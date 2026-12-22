---
type: snippet
level: 1-foundation
subject: Object-oriented Python
source: programming_cookbook/oop_class/inheritence.py
tags: [programming/oop-class, level/1-foundation]
---
# Inheritance

Map: [[Object-oriented Python (map)]] · Source: `programming_cookbook/oop_class/inheritence.py`

> [!abstract] Overview *(added)*
> **Inheritance** lets a class reuse and extend another: `class Dog(Animal)` gets every method of `Animal` and can override some of them. The code shows three related object-oriented ideas:
>
> - **Encapsulation:** `BankAccount` hides its balance in `self.__balance`; the double underscore triggers name mangling, so it is reached only through methods such as `deposit` and `get_balance`.
> - **Inheritance:** `Dog` inherits `speak` from `Animal`.
> - **Polymorphism / duck typing:** `Cat` does not inherit from `Animal`, yet it can be used wherever something with a `speak()` method is expected.
>
> See also [[Abstract classes]].

## Code

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance
    
class Animal:
    def speak(self):
        print("This animal makes a sound.")

class Dog(Animal):  # Inherits from Animal
    pass

class Cat:
    def speak(self):
        print("Meow")


# Common interface
for animal in (Cat(), Dog()):
    animal.speak()


class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")
```
