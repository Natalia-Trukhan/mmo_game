import random
from abc import ABC, abstractmethod
from typing import Final, final


# Abstract base class defining shared attributes, validation, and combat interface for all heroes
class Hero(ABC):
    __MAX_HP: float = 300.0
    __MAX_ATTACK: float = 500.0
    __MAX_SPEED: int = 100

    # Initialize hero state and clamp maximum caps using property setters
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

    # Return the hero's name
    @final
    @property
    def name(self) -> str:
        return self.__name

    # Validate and assign a non-empty hero name
    @final
    @name.setter
    def name(self, name: str) -> None:
        if not name:
            raise ValueError("Hero name cannot be empty.")
        self.__name = name

    # Return current hit points
    @final
    @property
    def hp(self) -> int:
        return self.__hp

    # Clamp hit points within [0, __MAX_HP] and mark hero dead at zero or below
    @final
    @hp.setter
    def hp(self, hp: int) -> None:
        self.__hp = int(min(max(0.0, hp), self.__MAX_HP))
        if self.__hp <= 0:
            self.__alive = False

    # Return whether the hero is still alive
    @final
    @property
    def is_alive(self) -> bool:
        return self.__alive

    # Alias getter for the hero's alive state
    @final
    @property
    def active(self) -> bool:
        return self.__alive

    # Update the hero's alive flag
    @final
    @active.setter
    def active(self, active: bool) -> None:
        self.__alive = active

    # Return the hero's speed stat
    @final
    @property
    def speed(self) -> int:
        return self.__speed

    # Clamp speed within [0, __MAX_SPEED]
    @final
    @speed.setter
    def speed(self, speed: int) -> None:
        self.__speed = min(max(0, speed), self.__MAX_SPEED)

    # Format core hero status for display
    def __str__(self) -> str:
        return f"{self.name}, hp: {self.hp}/{self.__MAX_HP}, {'Alive' if self.__alive else 'Dead'}"

    # Subtract non-negative incoming damage from current hit points
    def take_damage(self, damage: int) -> None:
        self.hp -= max(0, damage)

    # Roll a random attack value up to the hero's maximum attack cap
    def make_attack(self) -> float:
        return random.uniform(0.0, self.__MAX_ATTACK)

    # Trigger class-specific special ability and describe the action
    @abstractmethod
    def ability(self) -> str:
        ...