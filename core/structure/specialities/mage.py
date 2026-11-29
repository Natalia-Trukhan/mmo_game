from abc import ABC

from typing_extensions import override, final, Final

from core.structure.base.hero import Hero


# Abstract specialization for spellcasters using mana for attacks and damage mitigation
class Mage(Hero, ABC):
    __MAX_MANA: Final[int] = 900
    __MIN_MANA: Final[int] = 0
    __STEP_LOWER_MANA: Final[float] = 0.10
    __ATTACK_MANA_DIVIDER: Final[float] = 0.20

    # Initialize mage attributes and starting mana
    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed, mana: int) -> None:
        super().__init__(name, hp, max_attack, speed)
        self.mana = mana

    # Return current mana value
    @final
    @property
    def mana(self) -> int:
        return self.__mana

    # Clamp mana within allowed minimum and maximum limits
    @final
    @mana.setter
    def mana(self, mana: int) -> None:
        self.__mana = min(max(self.__MIN_MANA, mana), self.__MAX_MANA)

    # Append mana count to the base hero string representation
    @override
    def __str__(self):
        return f'{super().__str__()}, mana: {self.mana}.'

    # Halve incoming damage and reduce mana by a step percentage when hit
    @override
    def take_damage(self, damage: float) -> None:
        super().take_damage(int(damage / 2))
        self.mana -= int(self.mana * self.__STEP_LOWER_MANA)

    # Spend mana based on rolled attack damage; return 0 if mana is depleted
    @override
    def make_attack(self) -> float:
        if self.mana <= self.__MIN_MANA:
            return 0
        value_attack = super().make_attack()
        self.mana -= int(value_attack * self.__ATTACK_MANA_DIVIDER)
        return value_attack