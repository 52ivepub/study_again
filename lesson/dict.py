author = {
    'name': 'Kirill',
    'age': 18,
}

# print(author.get('names', 'Ничего'))  # получить значение избегая ошибки если его нет
author['age'] = 19
author['is_mentor'] = True
author.pop('name')
print(author)

for cat, val in list(author.items()):
    print(f'{cat}-{val}')
# print(author.items())

