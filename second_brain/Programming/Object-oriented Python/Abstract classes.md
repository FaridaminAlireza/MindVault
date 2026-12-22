---
type: snippet
subject: Object-oriented Python
---
# Abstract classes

Index: [[Programming/Object-oriented Python/index|Object-oriented Python index]]

> [!abstract] ⁂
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
