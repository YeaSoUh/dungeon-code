from character import Hero, Enemy
from inventory import Inventory
from items import Weapon, Potion
hero = Hero("Lunara", 100, 20)
enemy = Enemy("Goblin", 50, 20)
hero.inventory = Inventory()
hero.inventory.add_item(Weapon("Сталевий меч", 5))
hero.inventory.add_item(Potion("Мале зілля", 30))
hero.inventory.add_item(Weapon("Сокира", 10))
print("\n=== ГЕРОЙ ===")
hero.show_role()
print(f"HP: {hero.hp}/{hero.max_hp}; атака: {hero.attack}")
hero.inventory.show_items()
print("\n=== ВИКОРИСТОВУЄМО МЕЧ ===")
hero.inventory.use_item(0, hero)
print("Нова сила атаки:", hero.attack)
print("\n=== БИТВА ===")
while hero.is_alive() and enemy.is_alive():
    hero.attack_target(enemy)
    if enemy.is_alive():
        enemy.attack_target(hero)
print("Перемога!" if hero.is_alive() else "Поразка!")