#!/usr/bin/env python3
from abc import ABC, abstractmethod

class Creature(ABC):
    def __init__(self, name: str, ctype: str):
        self.name = name
        self.ctype = ctype

    @abstractmethod
    def attack(self) -> str:
        ...

    def describe(self) -> str:
        return f"{self.name} is a {self.ctype} type Creature"
    

class Flameling(Creature):
    def __init__(self, name: str, ctype: str):
        super().__init__(name, ctype)

    def attack(self) -> str:
        return f"{self.name} uses Ember!"
    

class Pyrodon(Creature):
    def __init__(self, name: str, ctype: str):
        super().__init__(name, ctype)

    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self, name: str, ctype: str):
        super().__init__(name, ctype)

    def attack(self) -> str:
        return f"{self.name} uses Water Gun!"


class Torragon(Creature):
    def __init__(self, name: str, ctype: str):
        super().__init__(name, ctype)

    def attack(self) -> str:
        return f"{self.name} uses Hydro Pump!"


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        ...


class FlameFactory(CreatureFactory):
    def create_base(self) -> Flameling:
        return Flameling("Flameling", "Fire")
    
    def create_evolved(self) -> Pyrodon:
        return Pyrodon("Pyrodon", "Fire/Flying")
    

class AquaFactory(CreatureFactory):
    def create_base(self) -> Aquabub:
        return Aquabub("Aquabub", "Water")
    
    def create_evolved(self) -> Torragon:
        return Torragon("Torragon", "Water")
