#!/usr/bin/env python3
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy, BattleStrategy
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0 import FlameFactory, AquaFactory, CreatureFactory

flame_factory = FlameFactory()
aqua_factory = AquaFactory()
heal_factory = HealingCreatureFactory()
transform_factory = TransformCreatureFactory()

normal = NormalStrategy()
aggresive = AggressiveStrategy()
defensive = DefensiveStrategy()


def fight_start(creature1, creature2) -> None:
    print(
        f"{creature1.describe()}\n"
        "vs.\n"
        f"{creature2.describe()}\n"
        "now fight!"
        )


def battle(opponents) -> None:
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            creature1 = opponents[i][0].create_base()
            creature2 = opponents[j][0].create_base()
            
            print("\n* Battle *")
            fight_start(creature1, creature2)
            try:
                opponents[i][1].act(creature1)
                opponents[j][1].act(creature2)
            except ValueError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


def tournament0():
    opponents = (
        (flame_factory, normal),
        (heal_factory, defensive)
    )
    print("Tournament 0 (basic)")
    display(opponents)
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    print("\n* Battle *")
    battle(opponents)


def tournament1():
    opponents  = (
        (flame_factory, aggresive),
        (heal_factory, defensive)
    )
    print("Tournament 1 (error)")
    display(opponents)
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    print("\n* Battle *")
    battle(opponents)


def tournament2():
    opponents = (
        (aqua_factory, normal),
        (heal_factory, defensive),
        (transform_factory, aggresive)
    )
    print("Tournament 2 (multiple)")
    display(opponents)
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    battle(opponents)


def display(battle: list):
    print("[", end="")
    listed = []
    for tup in battle:
        string = ' (' + "+".join(
            str(item.__class__.__name__)
            .replace("Factory", "")
            .replace("Strategy", "")
            .replace("Creature", "")
            for item in tup
            ) + ')'
        listed.append(string)
    print(",".join(listed) + ' ]')


def main() -> None:
    tournament0()
    print()
    tournament1()
    print()
    tournament2()
        

if __name__ == "__main__":
    main()