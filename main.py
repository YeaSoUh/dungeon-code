from character import Hero, Enemy
 
hero = Hero("Arin", 100, 25)
enemy = Enemy("Goblin", 60, 10)
 
print("=== DUNGEON CODE ===")
print("Починається бій!")
 
print("\nНаш герой:")
print(hero.name, "| HP:", hero.hp, "| Attack:", hero.attack)
 
print("\nНаш ворог:")
print(enemy.name, "| HP:", enemy.hp, "| Attack:", enemy.attack)
 
while hero.is_alive() and enemy.is_alive():
    print("\n--- Хід героя ---")
    hero.attack_target(enemy)
 
    if enemy.is_alive():
        print("\n--- Хід ворога ---")
        enemy.attack_target(hero)
 
print("\n=== РЕЗУЛЬТАТ БОЮ ===")
 
if hero.is_alive():
    print("Перемога! Герой переміг!")
else:
    print("Поразка! Герой загинув!")