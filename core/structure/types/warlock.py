# TODO витрачає власне здоров\я для значного підсилення атаки
from typing import override, Final

from core.structure.specialities.mage import Mage


# Spellcaster subclass using escalating curse damage and demon mana debt mechanics
class Warlock(Mage):
    __BASE_CURSE: Final[float] = 0.10
    __CREDIT_HP_TAX: Final[int] = 25
    __UPDATE_MANA: Final[int] = 50

    # Initialize warlock attributes and curse/debt tracking state
    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, mana: int) -> None:
        super().__init__(name, hp, max_attack, speed, mana)

        self.__curse_value: float = self.__BASE_CURSE
        self.__credit_mana_gift: float = 0
        self.__is_in_dept: bool = False
        self.amount_curse_attack: int = 3

    # Format warlock status including current mana debt state
    @override
    def __str__(self) -> str:
        credit_status = "In debt" if self.__is_in_dept else "Not in debt."
        return f"Warlock: {super().__str__()}, {credit_status} - {self.__credit_mana_gift} mana."

    # Apply curse bonus damage, trigger demon mana loan at 0 mana, and pay off debt with HP
    @override
    def make_attack(self) -> float:
        attack = super().make_attack()
        if not self.__is_in_dept and self.amount_curse_attack > 0:
            attack += attack * self.__curse_value
            self.amount_curse_attack -= 1
            self.__curse_value += self.__BASE_CURSE
        if self.mana <= 0 and not self.__is_in_dept:
            print(f"Warlock has no mana and he receives from Demon a gift - 300 mana.")
            self.__is_in_dept = True
            self.mana = 300
            self.__credit_mana_gift = 300

        if self.__is_in_dept and self.__credit_mana_gift > 0:
            self.hp -= self.__CREDIT_HP_TAX
            self.__credit_mana_gift -= self.__UPDATE_MANA
            if self.__credit_mana_gift <= 0:
                self.__is_in_dept = False
                self.__credit_mana_gift = 0.0
                print("Warlock returned the dept to the Demon.")
        return attack

    # Refresh curse charges or report availability/debt status
    @override
    def ability(self) -> str:
        if self.__is_in_dept:
            return f"Warlock cannot use curse while in dept to the Demon!"
        if self.amount_curse_attack <= 0:
            self.amount_curse_attack = 3
            self.__curse_value = self.__BASE_CURSE
            return "Warlock resume curse charges!"
        return "Warlock prepares curse!"