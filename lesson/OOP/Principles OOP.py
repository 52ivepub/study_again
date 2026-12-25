# 1. Инкапсуляция - сокрытие атрибутов для защиты и гибкости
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


# 2. Наследование - перенятие методов и атрибутов родительского
# класса для избежания повтора кода

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class TesterQA(Employee):
    def work(self):
        print(f'{self.name} тестирует код')


#  В дочерних __init__ нужно использовать метод super()
class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def work(self):
        print(f'{self.name} пишет код {self.language}')


class Designer(Employee):
    def work(self):
        print(f'{self.name} рисует интерфейс')


devel1 = Developer('Egor', 100, 'Python')
design1 = Designer('Ula', 1100)
test1 = TesterQA('Olya', 800)
# design1.work()
# devel1.work()
# test1.work()


# 3. Полиморфизм - у классов должен быть одинаковый интерфейс
# в нашем случае одинаковые методы work() то есть одинаковый интерфейс
# у одинаковых названий методов может быть разная логика
team = [devel1, design1, test1]

for member in team:
    member.work()





































