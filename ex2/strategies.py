from abc import ABC, abstractmethod
from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> str:
        ...

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if not self.is_valid(creature):
            raise ValueError(
                f"{creature.name} not valid "
                "for NormalStrategy"
            )
        return creature.attack()

    def is_valid(self, creature: Creature) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if not isinstance(creature, TransformCapability):
            raise ValueError(
                f"{creature.name} not valid "
                "for AggressiveStrategy"
            )
        output = [
            creature.transform(),
            creature.attack(),
            creature.revert()
        ]
        return "\n".join(output)

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if not isinstance(creature, HealCapability):
            raise ValueError(
                f"{creature.name} not valid "
                "for DefensiveStrategy"
            )
        output = [
            creature.attack(),
            creature.heal()
        ]
        return "\n".join(output)

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
