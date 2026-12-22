---
type: snippet
level: 3-advanced
subject: Object-oriented Python
source: programming_cookbook/oop_class/abstract.py
tags: [programming/oop-class, level/3-advanced]
---
# Abstract classes

Map: [[Object-oriented Python (map)]] · Source: `programming_cookbook/oop_class/abstract.py`

> [!abstract] Overview *(added)*
> An **abstract class** defines an interface that subclasses must fill in. Inheriting from `abc.ABC` and marking a method with `@abstractmethod` means the base class (`Vehicle`) cannot be instantiated, and any subclass (`Car`) must implement `start_engine` before it can be created — otherwise Python raises `TypeError`. It is a way to enforce a contract across related classes. See also [[Inheritance]].

## Code

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

car = Car()
car.start_engine()
```
