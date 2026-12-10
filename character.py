class Hero:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
 
    @property
    def hp(self):
        return self._hp
 
    @hp.setter
    def hp(self, value):
        if value < 0:
            self._hp = 0
        elif value > self.max_hp:
            self._hp = self.max_hp
        else:
            self._hp = value
 
    def is_alive(self):
        return self.hp > 0
 
    def take_damage(self, damage):
        self.hp -= damage
        print(self.name, "отримав шкоду:", damage)
        print("Залишилося HP:", self.hp)
 
    def attack_target(self, target):
        print(self.name, "атакує", target.name)
        target.take_damage(self.attack)
 
 
class Enemy:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
 
    def is_alive(self):
        return self.hp > 0
 
    def take_damage(self, damage):
        self.hp -= damage
 
        if self.hp < 0:
            self.hp = 0
 
        print(self.name, "отримав шкоду:", damage)
        print("Залишилося HP:", self.hp)
 
    def attack_target(self, target):
        print(self.name, "атакує", target.name)
        target.take_damage(self.attack)