# TODO лікування
from typing import override, Final

from core.structure.specialities.mage import Mage


# Spellcaster subclass refunding part of spent mana on attack and meditating for mana and HP
class Wizard(Mage):
    __UPDATE_MANA_COEF: Final[float] = 0.50
    __MEDITATION_MANA_REGEN: Final[int] = 150
    __MEDITATION_HP_COST: Final[int] = 30

    __UPDATE_HEALTH: Final[float] = 0.50
    __FIX_UPDATE_HEALTH: Final[int] = 100

    # Initialize wizard attributes
    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, mana: int) -> None:
        super().__init__(name, hp, max_attack, speed, mana)

    # Format wizard status string
    @override
    def __str__(self) -> str:
        return f"Wizard: {super().__str__()}."

    # Refund a fraction of mana spent during the attack
    @override
    def make_attack(self) -> float:
        mana_before_attack = self.mana
        damage = super().make_attack()
        mana_after_attack = self.mana
        self.mana += int((mana_before_attack - mana_after_attack) * self.__UPDATE_MANA_COEF)

        return damage

    # Meditate to recover mana and HP when mana is depleted, spending HP if strong enough
    @override
    def ability(self) -> str:
        if self.mana <= 0:
            print("Wizard does not have enough mana, he will recover..")
            if self.hp < self.__MEDITATION_HP_COST:
                return "Wizard is too weak and isn't able to recover mana.."
            else:
                print("Wizard is strong and is able to recover mana..")
                self.mana += self.__MEDITATION_MANA_REGEN
                self.hp -= self.__MEDITATION_HP_COST
                if self.hp >= 100:
                    self.hp += int(self.hp * self.__UPDATE_HEALTH)
                else:
                    self.hp += self.__FIX_UPDATE_HEALTH
            return f"Wizard increases mana. Mana is {self.mana}."
        else:
            return f"Wizard is strong and has enough mana - mana is {self.mana}."