from abc import ABC
from typing import Final, final, override

from core.structure.base.hero import Hero


# Abstract specialization for melee fighters that absorb damage with armor
# ABC має бути останнім
class Warrior(Hero, ABC):
    __MAX_ARMOR: Final[int] = 100
    __DELTA_ARMOR: Final[int] = 10

    # Initialize warrior attributes and starting armor
    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed, armor: int) -> None:
        super().__init__(name, hp, max_attack, speed)
        # Properties.Setter
        self.armor = armor

    # Return current armor rating
    @final
    @property
    def armor(self) -> int:
        return self.__armor

    # Clamp armor within [0, __MAX_ARMOR]
    @final
    @armor.setter
    def armor(self, armor: int) -> None:
        self.__armor = min(max(0, armor), self.__MAX_ARMOR)

    # Append armor rating to the base hero string representation
    @override
    def __str__(self) -> str:
        return f"{super().__str__()}, armor: {self.armor}."

    # Reduce incoming damage by current armor and degrade armor by __DELTA_ARMOR
    @override
    def take_damage(self, damage: float) -> None:
        super().take_damage(int(damage - self.armor))
        self.armor -= self.__DELTA_ARMOR