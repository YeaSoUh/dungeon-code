from character import Hero, Enemy
 
hero = Hero("Arin", 100, 25)
hero2 = Hero("Golem", 160, 12)
enemy = Enemy("Goblin", 60, 10)
enemy2 = Enemy("Skeleton", 50, 15)
 
print("=== DUNGEON CODE ===")
print("Починається новий бій!")
 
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

print("\nПочинається новий бій!")

print("\nНаш герой:")
print(hero2.name, "| HP:", hero2.hp, "| Attack:", hero2.attack)
 
print("\nНаш ворог:")
print(enemy2.name, "| HP:", enemy2.hp, "| Attack:", enemy2.attack)
 
while hero2.is_alive() and enemy2.is_alive():
    print("\n--- Хід героя ---")
    hero2.attack_target(enemy2)
 
    if enemy.is_alive():
        print("\n--- Хід ворога ---")
        enemy2.attack_target(hero2)
 
print("\n=== РЕЗУЛЬТАТ БОЮ ===")
 
if hero2.is_alive():
    print("Перемога! Герой переміг!")
else:
    print("Поразка! Герой загинув!")