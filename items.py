class Item:
    def __init__(self, name):
        self.name = name
    def use(self, character):
        print(f"{self.name} не має особливої дії")

class Weapon(Item):
    def __init__(self, name, bonus_attack):
        super().__init__(name)
        self.bonus_attack = bonus_attack
    def use(self, character):
        character.attack += self.bonus_attack
        print(f"{character.name} отримав +{self.bonus_attack} до атаки")

class Potion(Item):
    def __init__(self, name, heal_amount):
        super().__init__(name)
        self.heal_amount = heal_amount
    def use(self, character):
        old_hp = character.hp
        character.hp = min(character.max_hp, character.hp + self.heal_amount)
        print(f"{character.name} відновив {character.hp - old_hp} HP")