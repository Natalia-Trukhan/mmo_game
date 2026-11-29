import random
from typing import final, Final, override

from core.structure.specialities.warrior import Warrior


# Final melee warrior subclass with boosted attack power and random HP adjustment on ability use
@final
class Berserk(Warrior):
    __ATTACK_COEF: Final[float | int] = 1.5

    # Initialize berserk attributes and scale maximum attack by __ATTACK_COEF
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, armor: int) -> None:
        super().__init__(name, hp, int(max_attack * self.__ATTACK_COEF), speed, armor)

    # Format berserk status string
    @override
    def __str__(self) -> str:
        return f"Berserk: {super().__str__()}."

    # Adjust HP randomly within [-5, 10] when entering berserk state
    @override
    def ability(self) -> str:
        self.hp += random.randint(-5, 10)
        return "Berserking."