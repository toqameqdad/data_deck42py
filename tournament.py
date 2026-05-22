
from typing import List, Tuple, Type
from ex0.factories import FlameFactory, AquaFactory, CreatureFactory
from ex1.factories import (
    HealingCreatureFactory,
    TransformCreatureFactory
)
from ex2.strategies import (
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    BattleStrategy
)


def battle(
    opponents: List[Tuple[Type[CreatureFactory], BattleStrategy]],
    tournament_name: str
) -> None:

    print(f"Tournament {tournament_name}")

    formatted = []

    for factory_cls, strategy in opponents:
        factory = factory_cls()
        creature = factory.create_base()

        strategy_name = (
            type(strategy).__name__.replace("Strategy", "")
        )

        formatted.append(
            f"({creature.name}+{strategy_name})"
        )

    print(f"[ {', '.join(formatted)} ]")
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    creatures = []

    for factory_cls, strategy in opponents:
        factory = factory_cls()
        creature = factory.create_base()
        creatures.append((creature, strategy))

    for i in range(len(creatures)):
        for j in range(i + 1, len(creatures)):

            c1, s1 = creatures[i]
            c2, s2 = creatures[j]

            print("\n* Battle *")
            print(
                f"{c1.describe()}\n"
                f"vs.\n"
                f"{c2.describe()}\n"
                f"now fight!"
            )

            try:
                print(s1.act(c1))
                print(s2.act(c2))

            except ValueError as e:
                print(
                    f"Battle error, aborting tournament: {e}"
                )
                return


def main() -> None:
    scenarios = [
        (
            "0 (basic)",
            [
                (FlameFactory, NormalStrategy()),
                (HealingCreatureFactory, DefensiveStrategy())
            ]
        ),

        (
            "1 (error)",
            [
                (FlameFactory, AggressiveStrategy()),
                (HealingCreatureFactory, DefensiveStrategy())
            ]
        ),

        (
            "2 (multiple)",
            [
                (AquaFactory, NormalStrategy()),
                (HealingCreatureFactory, DefensiveStrategy()),
                (TransformCreatureFactory, AggressiveStrategy())
            ]
        )
    ]

    for name, opponents in scenarios:
        battle(opponents, name)


if __name__ == "__main__":
    main()
