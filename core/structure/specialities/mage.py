from abc import ABC

from typing_extensions import override, final, Final

from core.structure.base.hero import Hero


class Mage(Hero, ABC):
    __MAX_MANA: Final[int] = 900
    __MIN_MANA: Final[int] = 0
    __STEP_LOWER_MANA: Final[float] = 0.10
    __ATTACK_MANA_DIVIDER: Final[float] = 0.20

    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed, mana: int) -> None:
        super().__init__(name, hp, max_attack, speed)
        self.mana = mana

    @final
    @property
    def mana(self) -> int:
        return self.__mana

    @final
    @mana.setter
    def mana(self, mana: int) -> None:
        self.__mana = min(max(self.__MIN_MANA, mana), self.__MAX_MANA)

    @override
    def __str__(self):
        return f'{super().__str__()}, mana: {self.mana}.'

    @override
    def take_damage(self, damage: float) -> None:
        super().take_damage(int(damage / 2))
        self.mana -= int(self.mana * self.__STEP_LOWER_MANA)

    @override
    def make_attack(self) -> float:
        if self.mana <= self.__MIN_MANA:
            return 0
        value_attack = super().make_attack()
        self.mana -= int(value_attack * self.__ATTACK_MANA_DIVIDER)
        return value_attack

