from items import Weapon, Potion

class Inventory:
    def __init__(self):
        self.items = []
    def add_item(self, item):
        self.items.append(item)
    def count_items(self):
        return len(self.items)
    
    def show_items(self):
        if not self.items:
            print("Інвентар порожній")
            return
        for number, item in enumerate(self.items, start = 1):
            print(f"{number}. {item.name}")
    def use_item(self, index, hero):
        if 0 <= index < len(self.items):
            item = self.items[index]
            if hasattr(item, "use"):
                item.use(hero)
            else:
                print("Цей предмет не можна використати")
        else:
            print("Предмет не знайдено")
    def get_item_names(self):
        return list(
            map(lambda item: item.name, self.items)
        )
    def get_potion_names(self):
        return list(
            map(lambda item: item.name, filter(lambda item: isinstance(item, Potion), self.items))
        )
    def get_items_with_use(self):
        return list(
            filter(lambda item: hasattr(item, "use"), self.items)
        )
    def get_weapons(self):
        return list(
            filter(lambda item: isinstance(item, Weapon), self.items)
        )
    