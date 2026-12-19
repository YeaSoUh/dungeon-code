from items import Weapon, Potion
from inventory import Inventory

inventory = Inventory()
sword = Weapon("Сталевий меч", 5)
potion = Potion("Мале зілля", 30)

inventory.add_item(sword)
inventory.add_item(potion)

print("Усі предмети:")
inventory.show_items()
print("\nНазви предметів:")
print(inventory.get_item_names())
print("\nПредмети з методом use:")
for item in inventory.get_items_with_use():
    print(item.name)