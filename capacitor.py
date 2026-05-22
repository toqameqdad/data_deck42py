from typing import Protocol

from ex1.factories import (
    HealingCreatureFactory,
    TransformCreatureFactory,
)
from ex1.creatures import (
    Sproutling,
    Bloomelle,
)


class Transformable(Protocol):
    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...

    def describe(self) -> str:
        ...

    def attack(self) -> str:
        ...


def test_healing(factory: HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")

    base: Sproutling = factory.create_base()
    evolved: Bloomelle = factory.create_evolved()

    print("base:")
    print(base.describe())
    print(base.attack())
    print(base.heal())

    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.heal())


def test_transform(factory: TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")

    base: Transformable = factory.create_base()
    evolved: Transformable = factory.create_evolved()

    print("base:")
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())

    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


def main() -> None:
    healing_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    test_healing(healing_factory)
    test_transform(transform_factory)


if __name__ == "__main__":
    main()
