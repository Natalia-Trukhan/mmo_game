from enum import Enum, auto


# Enumeration of available hero archetypes used when populating squads
class HeroType(Enum):

    PALADIN = auto()
    BERSERK = auto()
    WIZARD = auto()
    WARLOCK = auto()
    HUNTER = auto()
    ELF = auto()