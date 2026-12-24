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

print("Усі предмети:")
inventory.show_items()
print("\nНазви предметів:")
print(inventory.get_item_names())
print("\nПредмети з методом use:")
for item in inventory.get_items_with_use():
    print(item.name)