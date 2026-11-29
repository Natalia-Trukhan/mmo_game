from typing import final, Final, override

from core.structure.specialities.warrior import Warrior


# Final armored warrior subclass with boosted starting armor and periodic HP blessing
@final
class Paladin(Warrior):
    __ARMOR_COEF: Final[float|int] = 1.5
    __HP_DELTA: Final[int] = 5

    # Initialize paladin attributes and scale starting armor by __ARMOR_COEF
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, armor: int) -> None:
        super().__init__(name, hp, max_attack, speed, int(armor * self.__ARMOR_COEF))

    # Format paladin status string
    @override
    def __str__(self) -> str:
        return f"Paladin: {super().__str__()}"

    # Restore a fixed amount of HP when using blessing
    @override
    def ability(self) -> str:
        self.hp += self.__HP_DELTA
        return "Blessing"