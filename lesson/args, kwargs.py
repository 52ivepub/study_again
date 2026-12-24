#
# def print_alexander():
#     birth_year = 356
#     print('Alexander the Great was born in', birth_year, 'BC.')
#     print(f'локальная область видимости функции print_alexander: {locals()}')
#
#
# print_alexander()
#
#
# print()
from itertools import count


def make_circle(x, y, radius, line_width, fill):
    pass


make_circle(x=200, y=100, radius=34, line_width=2.3, fill=True)

def draw_line(symbol, count=10):
    print(symbol*count)

draw_line('*')    # функция работает потому что указано значение  второго параметра по умолчанию


def get_sum(*args):
    print(args)
    print(type(args))


# get_sum(1,2,3)
# get_sum(4,5,6)
# get_sum(7,8,9 )

def conclusion_info(name, *args, **kwargs):
    print(name, args)
    print(kwargs)

# conclusion_info('Kirill', 1, 2, 3, country=12, ff=True)


def get_average(*args):
    return sum(args)/len(args)


# print(get_average(1, 2, 3))



def calculate_total(price, quantity, has_discount: bool):
    total = price * quantity
    if has_discount == True:
        total -= 10
    return total

print(calculate_total(price=15, quantity=2, has_discount='yes'))   # АНОТАЦИЯ ТИПОВ



















