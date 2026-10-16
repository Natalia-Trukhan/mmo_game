from abc import ABC
from typing import Final, override, final

from core.structure.base.hero import Hero



class Archer(Hero, ABC):
    __MAX_CHARGES: Final[int] = 500
    __MIN_CHARGES: Final[int] = 0
    __LOWER_CHARGES: Final[float] = 0.20

    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed, charges: int) -> None:
        super().__init__(name, hp, max_attack, speed)
        self.charges = charges

    @final
    @property
    def charges(self) -> int:
        return int(self.__charges)

    @final
    @charges.setter
    def charges(self, charges: int) -> None:
        self.__charges = min(max(self.__MIN_CHARGES, charges), self.__MAX_CHARGES)

    @override
    def __str__(self):
        return f'{super().__str__()}, charges: {self.charges}.'

    @override
    def take_damage(self, damage: float) -> None:
        super().take_damage(int(damage))

    @override
    def make_attack(self) -> float:
        if self.charges <= self.__MIN_CHARGES:
            return 0
        value_attack = super().make_attack()
        self.__charges -= (value_attack * self.__LOWER_CHARGES)
        return value_attack
