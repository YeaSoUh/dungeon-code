def create_hero(name, stats):
    hero = {
        "name": name,
        "hp": stats["hp"],
        "attack": stats["attack"],
        "defense": stats["defense"],
        "level": stats["level"],
    }
    return hero