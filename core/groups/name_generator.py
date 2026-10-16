from random import choice

from random import choice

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

def generate_name() -> str:
    return f"{choice(first)} {choice(second)}"