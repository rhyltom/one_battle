import random

class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.max_hp = hp  # <-- MUITO IMPORTANTE
        self.attack = attack
        self.defense = defense
        self.is_defending = False

    def take_damage(self, damage):
        if self.is_defending:
            damage = max(0, damage - self.defense)
            self.is_defending = False

        self.hp -= damage

        if self.hp < 0:
            self.hp = 0

        return damage

    def deal_damage(self):
        return random.randint(self.attack - 2, self.attack + 2)

    def defend(self):
        self.is_defending = True