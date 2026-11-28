from character import create_hero

hero_stats = {
    "hp": 120,
    "attack": 15,
    "defense": 20,
    "level": 1,
}

hero = create_hero("Serafina", hero_stats)
print("Dungeon Code")
print("Героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])