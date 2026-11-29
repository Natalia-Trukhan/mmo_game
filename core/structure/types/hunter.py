from typing import final, override, Final

from core.structure.specialities.archer import Archer


# Final ranged archer subclass with a wolf pet that restores HP and charges
@final
class Hunter(Archer):
    __CHARGES_COEF: Final[float | int] = 0.20
    __UPDATE_HEALTH_COEF: Final[float | int] = 0.25

    __PET_RESTORE_CHARGES: Final[int] = 80
    __PET_HEAL: Final[int] = 40

    # Initialize hunter attributes and assign the wolf pet
    @override
    def __init__(self, name: str, hp: int, max_attack: int, speed: int, charges: int) -> None:
        super().__init__(name, hp, max_attack, speed, charges)
        self.__pet = "Wolf"

    # Format hunter status including pet name
    @override
    def __str__(self) -> str:
        return f"Hunter: {super().__str__()}, his pet {self.__pet}."

    # Boost HP and charges on high-damage attacks (>= 200)
    @override
    def make_attack(self) -> float:
        value_attack = super().make_attack()
        if value_attack >= 200:
            self.hp += int(self.hp * self.__UPDATE_HEALTH_COEF)
            self.charges += int(self.charges * self.__CHARGES_COEF)
        return value_attack

    # Call the wolf pet to restore charges and HP when either stat is 100 or lower
    @override
    def ability(self) -> str:
        if self.charges <= 100 or self.hp <= 100:
            print(f"Hunter signals his {self.__pet} for help.")

            self.charges += self.__PET_RESTORE_CHARGES
            self.hp += self.__PET_HEAL
            return f"{self.__pet} has given the charges {self.__PET_RESTORE_CHARGES} and the health {self.__PET_HEAL} to Hunter."
        else:
            return f"Hunter still has arrows, so do not need to call {self.__pet} for help."