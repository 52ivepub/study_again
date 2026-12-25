

# class GameCharacter:
#     def __init__(self, name, damage, health):
#         self.name = name
#         self.damage = damage
#         self.health = health
#
#     def attack(self):
#         return f'{self.name} applies {self.damage} damage'
#
#     def take_damage(self, amount):
#         self.health = self.health - amount
#         if self.health < 0: self.health = 0
#         return f'{self.name} receive {amount} damage. Health: {self.health}'
#
# user1 = GameCharacter('Bob', 3, 15)
#
# for i in range(2):
#     print(user1.attack())
#     print(user1.take_damage(1))
# print(f'health {user1.health}')


class Cart:
    def __init__(self, owner):
        self.items = []
        self.owner = owner

    def add_item(self, name, price):
        self.items.append({'name:': name, 'price:': price})
        return f'Добавлено {name}'

    def get_total(self):
        total = sum([i['price:'] for i in self.items])
        return f'Итого: {total}'

    def show_items(self):
        if self.items:
            products = [f'{i['name:']} - {i['price:']}' for i in self.items]
            return '\n'.join([i for i in products])
        else:

            return f'Корзина пуста'


cart1 = Cart('Bob')
# print(cart1.add_item('Phone', 500))
# print(cart1.add_item('Book', 900))
print(cart1.get_total())
print(cart1.show_items())

