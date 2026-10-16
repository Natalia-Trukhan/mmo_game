import random
from abc import ABC, abstractmethod
from typing import Final, final


class Hero(ABC):
    __MAX_HP: float = 300.0
    __MAX_ATTACK: float = 500.0
    __MAX_SPEED: int = 100

    def __init__(self, name: str, hp: int, max_attack: float, speed: int) -> None:
        # Properties Setters!
        self.name = name
        self.hp = max(1, hp)
        # Атрибути
        self.__MAX_ATTACK: Final[float] = min(max(1.0, max_attack), self.__MAX_ATTACK)
        self.__MAX_HP: Final[float] = min(max(1.0, hp), self.__MAX_HP)
        self.__alive: bool = True
        self.active = True
        self.__speed: int = speed

    @final
    @property
    def name(self) -> str:
        return self.__name

    @final
    @name.setter
    def name(self, name: str) -> None:
        if not name:
            raise ValueError("Hero name cannot be empty.")
        self.__name = name

    @final
    @property
    def hp(self) -> int:
        return self.__hp

    @final
    @hp.setter
    def hp(self, hp: int) -> None:
        self.__hp = int(min(max(0.0, hp), self.__MAX_HP))
        if self.__hp <= 0:
            self.__alive = False

    @final
    @property
    def is_alive(self) -> bool:
        return self.__alive

    @final
    @property
    def active(self) -> bool:
        return self.__alive

    @final
    @active.setter
    def active(self, active: bool) -> None:
        self.__alive = active

    @final
    @property
    def speed(self) -> int:
        return self.__speed

    @final
    @speed.setter
    def speed(self, speed: int) -> None:
        self.__speed = min(max(0, speed), self.__MAX_SPEED)

    def __str__(self) -> str:
        return f"{self.name}, hp: {self.hp}/{self.__MAX_HP}, {'Alive' if self.__alive else 'Dead'}"

    def take_damage(self, damage: int) -> None:
        self.hp -= max(0, damage)

    def make_attack(self) -> float:
        return random.uniform(0.0, self.__MAX_ATTACK)

    @abstractmethod
    def ability(self) -> str:
        ...
