from random import choice

from random import choice

# Word pools used to compose random hero names
first = [
    "Dark", "Shadow", "Iron", "Storm", "Frost", "Blood", "Silver", "Golden",
    "Crystal", "Spectral", "Ancient", "Doom", "Flame", "Thunder", "Void",
    "Brave", "Silent", "Wild", "Grim", "Swift", "Rogue", "Mystic", "Savage"
]

second = [
    "Blade", "Fang", "Heart", "Soul", "Strike", "Shield", "Arrow", "Spell",
    "Whisper", "Rage", "Claw", "Shadow", "Spark", "Storm", "Embers",
    "Runner", "Hunter", "Weaver", "Walker", "Breaker", "Seeker", "Warden", "Guard"
]


# Combine one random prefix and one random suffix into a hero name
def generate_name() -> str:
    return f"{choice(first)} {choice(second)}"
