# 1.Инкапсуляция - сокрытие атрибутов для защиты и гибкости
#  настройки класса (одна черточка - защищенный, 2 черточки - приватный)

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


# bank1 = BankAccount(1000)
#
# print(bank1.get_balance())


# 2.Наследование - перенятие методов и атрибутов родительского класса для упрощения

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary



class Developer(Employee):

    def work(self):
        print(f'{self.name} пишет код')


class Designer(Employee):

    def work(self):
        print(f'{self.name} рисует интерфейс')


devel1 = Developer('Egor', 100)
design1 = Designer('Ula', 1100)
design1.work()
devel1.work()









