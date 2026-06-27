#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory, CreatureFactory

def test_factory(factory: CreatureFactory) -> None:
    try:
        creature1 = factory.create_base()
        creature2 = factory.create_evolved()
    except AttributeError:
        print("\nCannot create the creature")
        return

    print(creature1.describe())
    print(creature1.attack())
    print(creature2.describe())
    print(creature2.attack())


def fight(
        factory1: CreatureFactory,
        factory2: CreatureFactory
        ) -> None:
    try:
        creature1 = factory1.create_base()
        creature2 = factory2.create_base()
    except AttributeError:
        print("\nCannot create the creature")
        return
    
    print(
        f"{creature1.describe()}\n"
        "vs.\n"
        f"{creature2.describe()}\n"
        "fight!"
        )
    print(creature1.attack())
    print(creature2.attack())


def main() -> None:
    print("Testing factory")
    test_factory(FlameFactory())
    print()
    test_factory(AquaFactory())
    print()
    print("Testing battle")
    fight(FlameFactory(), AquaFactory())


if __name__ == "__main__":
    main()