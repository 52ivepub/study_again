
def draw_symbol(text, count):
    print(text * count)

draw_symbol('*', 5)
draw_symbol('!', 3)
draw_symbol('$', 4)

# def print_ticket(name, film):
#     print(f'Билет для {name} на фильм {film}')
#
# print_ticket('Bob', 'Sunny')
# print_ticket('Jon', 'Aggg')
# print_ticket('Marly', 'Klll')

def get_double(x):
    return x * 2

result = get_double(5)
print(result + 1 )

def check_age(age):
    if age < 12:
        return "Ребенок"
    elif 12 <= age <= 17:
        return "Подросток"
    else:
        return "Взрослый"

print(check_age(19))

# 1.59.00