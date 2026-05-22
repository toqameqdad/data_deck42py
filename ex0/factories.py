from ex0.creatures import Creature, Flameling, Pyrodon, Aquabub, Torragon


class CreatureFactory:
    def create_base(self) -> Creature:
        raise NotImplementedError

    def create_evolved(self) -> Creature:
        raise NotImplementedError


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Flameling()

    def create_evolved(self) -> Creature:
        return Pyrodon()


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Aquabub()

    def create_evolved(self) -> Creature:
        return Torragon()
