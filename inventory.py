class Inventory:
    def __init__(self):
        self.items = []
    def add_item(self, item):
        self.items.append(item)
        print(f"До інвентаря додано: {item.name}")
    def show_items(self):
        if not self.items:
            print("Інвентар порожній")
            return
        for number, item in enumerate(self.items, start=1):
            print(f"{number}. {item.name}")
    def use_item(self, index, character):
        if index < 0 or index >= len(self.items):
            print("Предмету з таким номером немає")
            return
        item = self.items.pop(index)
        item.use(character)