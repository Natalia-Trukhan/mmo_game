# Turn-Based MMO Arena Battle Simulator

A console-based turn-based combat simulator built in Python using object-oriented programming principles, 
abstract base classes, type annotations, and enumerations. 
Two squads of randomly generated heroes face off round by round until one side has no surviving fighters left.

## Overview

The simulation centers around a `Battlefield` that initializes two `Squad` 
instances of a configured size and runs a round-based tournament loop. In each round:

1. One surviving hero is selected at random from each squad.
2. Turn order is determined by comparing hero `speed` values, breaking ties with a random shuffle.
3. The faster hero activates its special ability and attacks the opponent; if the opponent survives, 
a counterattack step follows.
4. Combat continues across rounds until a squad has no living heroes remaining or a draw occurs.

## Architecture & Key Modules

- **`main.py`** — Entry point that creates a `Battlefield` instance (squad size `3`) and starts the tournament via `fight()`.
- **`core/groups/battlefield.py`** — Implements `Battlefield`, 
managing squad matchups, turn initiative, round progression, console output, and match victory/draw resolution.
- **`core/groups/squad.py`** — Implements `Squad`, 
populating teams with random hero archetypes and randomized starting stats, 
querying surviving members, and selecting active fighters.
- **`core/groups/name_generator.py`** — Generates two-part hero names (`generate_name()`) from curated prefix and suffix lists.
- **`core/structure/hero_types.py`** — Defines `HeroType` (`Enum`) 
listing all available hero archetypes (`PALADIN`, `BERSERK`, `WIZARD`, `WARLOCK`, `HUNTER`, `ELF`).
- **`core/structure/base/hero.py`** — Defines the abstract base class `Hero` with encapsulated properties 
(`name`, `hp`, `is_alive`, `active`, `speed`), validation/clamping rules, shared combat methods 
(`take_damage`, `make_attack`), and the abstract `ability()` interface.

## Hero Specializations & Archetypes

### Specializations
- **`Warrior`** (`core/structure/specialities/warrior.py`) — 
Absorbs incoming damage using `armor` (capped at `100`) and reduces armor by `10` (`__DELTA_ARMOR`) after taking damage.
- **`Archer`** (`core/structure/specialities/archer.py`) — 
Tracks `charges` (up to `500`), spends charges proportional to rolled attack damage (`0.20` factor), 
and cannot deal attack damage when charges are depleted.
- **`Mage`** (`core/structure/specialities/mage.py`) — 
Tracks `mana` (up to `900`), halves incoming damage while losing a percentage (`0.10`) 
of current mana on hit, and spends mana proportional to attack damage (`0.20` factor).

### Concrete Hero Classes
- **`Paladin`** (`core/structure/types/paladin.py`) — Extends `Warrior` with a `1.5x` starting armor multiplier 
and a `Blessing` ability that restores `5` HP.
- **`Berserk`** (`core/structure/types/berserk.py`) — Extends `Warrior` with a `1.5x` maximum attack multiplier 
and a `Berserking` ability that applies a random HP change between `-5` and `10`.
- **`Elf`** (`core/structure/types/elf.py`) — Extends `Archer`, crafts `10` magic arrows from amulet energy 
when attacking with `0` charges, and can call upon the Forest when `charges <= 150` 
to restore `100` charges and heal `50` HP.
- **`Hunter`** (`core/structure/types/hunter.py`) — Extends `Archer` with a `"Wolf"` pet, gains bonus HP (`25%`) 
and charges (`20%`) on attacks of `200` or more, and calls the wolf for `+80` charges 
and `+40` HP when `charges <= 100` or `hp <= 100`.
- **`Warlock`** (`core/structure/types/warlock.py`) — Extends `Mage` with escalating curse 
damage (`+10%` per curse stack across `3` attacks), a demon mana loan (`300` mana when `mana <= 0`) 
that costs `25` HP per repayment step until cleared, and ability support to refresh curse charges.
- **`Wizard`** (`core/structure/types/wizard.py`) — Extends `Mage`, refunds `50%` of mana spent 
during an attack, and meditates when `mana <= 0` (if `hp >= 30`) to regenerate `150` mana at an HP 
cost while boosting HP (`+50%` if `hp >= 100`, otherwise `+100`).

## Running the Simulation

Ensure the project root is on your Python module path so `core.*` imports resolve cleanly, then run:

```bash
python main.py
```