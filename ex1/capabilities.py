from ex0 import CreatureFactory
from ex0.creatures import Creature
from abc import ABC, abstractmethod

class HealCapability(ABC):
    @abstractmethod
    def heal(self, target=None):
        ...


class TransformCapability(ABC):
    def __init__(self):
        self._boosted = False

    @abstractmethod
    def transform(self):
        ...

    @abstractmethod
    def revert(self):
        ...


class Sproutling(Creature, HealCapability):
    def __init__(self, name, ctype):
        super().__init__(name, ctype)

    def attack(self):
        return f"{self.name} uses Vine Whip!"

    def heal(self):
        return f"{self.name} heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self, name, ctype):
        super().__init__(name, ctype)

    def attack(self):
        return f"{self.name} uses Petal Dance!"

    def heal(self):
        return f"{self.name} heals it self and others for a large amount"


class Shiftling(Creature, TransformCapability):
    def __init__(self, name, ctype):
        Creature.__init__(self, name, ctype)
        TransformCapability.__init__(self)

    def attack(self):
        if self._boosted:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."

    def transform(self):
        self._boosted = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self):
        self._boosted = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self, name, ctype):
        Creature.__init__(self, name, ctype)
        TransformCapability.__init__(self)

    def attack(self):
        if self._boosted:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."

    def transform(self):
        self._boosted = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self):
        self._boosted = False
        return f"{self.name} stabilizes its form."


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling("Sproutling", "Grass")
    
    def create_evolved(self) -> Bloomelle:
        return Bloomelle("Bloomelle", "Grass/Fairy")


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling("Shiftling", "Normal")
    
    def create_evolved(self) -> Morphagon:
        return Morphagon("Morphagon", "Normal/Dragon")
