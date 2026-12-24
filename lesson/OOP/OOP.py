

user = {
    'name': 'Kirill',
    'age': 18,

}


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.is_human = True

    def say_hell(self):
        self.age += 1
        print(f'Hello , i {self.name}, age {self.age} ')




