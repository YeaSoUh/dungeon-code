from items import Weapon, Potion
from inventory import Inventory

inventory = Inventory()
sword = Weapon("Сталевий меч", 5)
potion = Potion("Мале зілля", 20)
fire_sword = Weapon("Вогняний меч", 25)
axe = Weapon("Крижана сокира", 40)
potion2 = Potion("Зілля здоров'я", 50)

inventory.add_item(sword)
inventory.add_item(potion)
inventory.add_item(fire_sword)
inventory.add_item(axe)
inventory.add_item(potion2)

print("Загальна кількість предметів:")
print(inventory.count_items())
print("Зброї:")
for item in inventory.get_weapons():
    print(item.name)
print("Зілля:")
print(inventory.get_potion_names())