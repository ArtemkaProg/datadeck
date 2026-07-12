from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability
from abc import ABC, abstractmethod

class BattleStrategy(ABC):
    @abstractmethod
    def act(self) -> None:
        ...

    @abstractmethod
    def is_valid(self) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise ValueError(f"Invalid Creature '{creature.name}' for this aggressive strategy")
        print(creature.attack())
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise ValueError(f"Invalid Creature '{creature.name}' for this deffensive strategy")
        print(creature.attack())
        print(creature.heal())
