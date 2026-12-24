

class GameCharacter:
    def __init__(self, name, damage, health):
        self.name = name
        self.damage = damage
        self.health = health

    def attack(self):
        return f'{self.name} applies {self.damage} damage'

    def take_damage(self, amount):
        self.health = self.health - amount
        if self.health < 0: self.health = 0
        return f'{self.name} receive {amount} damage. Health: {self.health}'

user1 = GameCharacter('Bob', 3, 15)

for i in range(2):
    print(user1.attack())
    print(user1.take_damage(1))
print(f'health {user1.health}')
