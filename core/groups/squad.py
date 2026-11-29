from random import choice, randint
from typing import final, Final

from core.groups.name_generator import generate_name
from core.structure.base.hero import Hero
from core.structure.hero_types import HeroType
from core.structure.types.berserk import Berserk
from core.structure.types.elf import Elf
from core.structure.types.hunter import Hunter
from core.structure.types.paladin import Paladin
from core.structure.types.warlock import Warlock
from core.structure.types.wizard import Wizard


@final
class Squad:
    # Create a squad of the given size and populate it with random heroes
    def __init__(self, size: int) -> None:
        self.__SIZE: Final[int] = size
        self.__HEROES: Final[list[Hero]] = []
        self.__fill()

    # Instantiate random hero types with randomized starting stats
    def __fill(self) -> None:
        for _ in range(self.__SIZE):
            match choice(list(HeroType)):
                case HeroType.PALADIN:
                    hero = Paladin(generate_name(), randint(200, 300), randint(40, 80), randint(35, 60),
                                   randint(40, 60))

                case HeroType.BERSERK:
                    hero = Berserk(generate_name(), randint(180, 280), randint(50, 90), randint(40, 60),
                                   randint(30, 50))

                case HeroType.WIZARD:
                    hero = Wizard(generate_name(), randint(150, 220), randint(60, 110), randint(60, 85),
                                  randint(250, 500))

                case HeroType.WARLOCK:
                    hero = Warlock(generate_name(), randint(140, 200), randint(70, 120), randint(65, 90),
                                   randint(100, 300))

                case HeroType.ELF:
                    hero = Elf(generate_name(), randint(160, 240), randint(50, 95), randint(75, 95), randint(100, 200))

                case HeroType.HUNTER:
                    hero = Hunter(generate_name(), randint(170, 250), randint(60, 100), randint(70, 90),
                                  randint(80, 180))

                case _:
                    raise ValueError("Hero type not found!")

            self.__HEROES.append(hero)

    # Format all heroes in the squad on separate lines
    def __str__(self) -> str:
        return "\n".join(str(hero) for hero in self.__HEROES)

    # Check whether at least one hero in the squad is still alive
    def any_alive(self) -> bool:
        return any(hero.is_alive for hero in self.__HEROES)

    # Select a random surviving hero from the squad
    def get_hero(self) -> Hero:
        alive_hero = [hero for hero in self.__HEROES if hero.is_alive]
        if not alive_hero:
            raise ValueError("No alive heroes found!")
        return choice(alive_hero)
