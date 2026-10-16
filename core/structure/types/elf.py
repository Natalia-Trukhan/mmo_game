from typing import override, final, Final

from core.structure.specialities.archer import Archer

@final
class Elf(Archer):

    __MAGIC_ARROW_RESTORE: Final[int] = 100
    __FOREST_HEAL: Final[int] = 50

    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, charges: int) -> None:
        super().__init__(name, hp, max_attack, speed, charges)

    @override
    def __str__(self) -> str:
        return f"Elf: {super().__str__()}, can ask the Forest for help!"

    @override
    def make_attack(self) -> float:
        if self.charges <= 0:
            print("Elf makes 10 magic arrows from a magic amulet energy!")
            self.charges += 10
        value_attack = super().make_attack()

        return value_attack

    @override
    def ability(self) -> str:
        if self.charges <= 150:
            print("Elf asks the Forest for help..")

            self.charges += self.__MAGIC_ARROW_RESTORE
            self.hp += self.__FOREST_HEAL

            return (f"The Forest blessed {self.name}! "
                f"Restored {self.__MAGIC_ARROW_RESTORE} arrows and healed {self.__FOREST_HEAL} HP.")
        else:
            return f"{self.name} has enough charges ({self.charges}) and does not need the Forest's help right now."
