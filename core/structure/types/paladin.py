from typing import final, Final, override

from core.structure.specialities.warrior import Warrior

@final
class Paladin(Warrior):
    __ARMOR_COEF: Final[float|int] = 1.5
    __HP_DELTA: Final[int] = 5
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, armor: int) -> None:
        super().__init__(name, hp, max_attack, speed, int(armor * self.__ARMOR_COEF))

    @override
    def __str__(self) -> str:
        return f"Paladin: {super().__str__()}"

    @override
    def ability(self) -> str:
        self.hp += self.__HP_DELTA
        return "Blessing"