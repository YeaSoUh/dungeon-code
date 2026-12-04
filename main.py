from character import create_hero

hero_stats = {
    "hp": 115,
    "attack": 20,
    "defense": 10,
    "level": 1,
}

hero = create_hero("Astrid", hero_stats)
print("Dungeon Code")
print("Героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])

hero_stats2 = {
    "hp": 110,
    "attack": 22,
    "defense": 13,
    "level": 1,
}

hero2 = create_hero("Celeste", hero_stats2)
print("Героїнку створено!")
print("Ім'я:", hero2["name"])
print("Здоров'я:", hero2["hp"])
print("Атака:", hero2["attack"])
print("Захист:", hero2["defense"])
print("Рівень:", hero2["level"])