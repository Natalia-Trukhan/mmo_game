from typing import final, Final

from core.groups.squad import Squad
from core.structure.base.hero import Hero

import random


@final
class Battlefield:
    # Initialize two competing squads of a fixed size
    def __init__(self, size: int) -> None:
        self.__SIZE: Final[int] = size
        self.__SQUAD_1: Final[Squad] = Squad(self.__SIZE)
        self.__SQUAD_2: Final[Squad] = Squad(self.__SIZE)

    # Run the turn-based battle loop until one squad has no living heroes left
    def fight(self) -> None:
        step: int = 1

        print("\n" + "═" * 67)
        print(f"  {'=' * 10} 🔥 INTER-CLAN TOURNAMENT: FIGHT STARTS! 🔥 {'=' * 10}")
        print("═" * 67)

        while self.__SQUAD_1.any_alive() and self.__SQUAD_2.any_alive():

            # Pick one active hero from each squad for the current round
            hero_1: Hero = self.__SQUAD_1.get_hero()
            hero_2: Hero = self.__SQUAD_2.get_hero()

            first: Hero
            second: Hero

            # Determine turn order based on speed; break ties randomly
            if hero_1.speed > hero_2.speed:
                first = hero_1
                second = hero_2
            elif hero_1.speed < hero_2.speed:
                first = hero_2
                second = hero_1
            else:
                list_heros = [hero_1, hero_2]
                random.shuffle(list_heros)
                first = list_heros[0]
                second = list_heros[1]

            print(f"\033[32mROUND: {step}. {first.name}(speed:{first.speed}) VS {second.name}(speed:{second.speed}).")
            print(f"⚡Initiative: {first.name} (Speed: {first.speed}) fights first!\033[0m")
            print()
            print(f"\033[38;5;242m{first}")
            print(f"{second}\033[0m")
            print()

            # Execute the first hero's ability and attack against the second hero
            def hero_1_attack() -> None:
                if first.is_alive and second.is_alive:
                    print(f"💥 Ability: {first.ability()}")
                    damage = first.make_attack()
                    second.take_damage(int(damage))
                    print(f"⚔️ Attack: {int(damage)}")
                    print(f"💚 Target condition: {second.hp}")
                    print()

            # Execute the second hero's counterattack against the first hero
            def hero_2_attack() -> None:
                if first.is_alive and second.is_alive:
                    print(f"💥 Ability: {second.ability()}")
                    damage = second.make_attack()
                    first.take_damage(int(damage))
                    print(f"⚔️ Attack: {int(damage)}")
                    print(f"💚 Target condition: {first.hp}")
                    print()

            print(f"▶STEP: 1. {first.name}.")
            hero_1_attack()
            if second.is_alive:
                print(f"▶STEP: 2 (counterattack). {second.name}.")
                hero_2_attack()
            print()
            # Increment round counter
            step += 1
            # Pause between rounds while both combatants remain alive
            if first.is_alive and second.is_alive:
                input("Tap to Enter to the next step: ")

        # Announce the final battle outcome
        if self.__SQUAD_1.any_alive():
            print("\033[36mSquad 1 Won!\033[0m")
        elif self.__SQUAD_2.any_alive():
            print("\033[36mSquad 2 Won!\033[0m")
        else:
            print("\033[36mDRAW!\033[0m")
