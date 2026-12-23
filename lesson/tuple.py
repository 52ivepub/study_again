my_tuple = ('Junior', 'Middle', 'Senior')

junior, middle, senior = my_tuple
print(junior)
print(middle)
print(senior)

my_set1 = {1, 2, 3, 4, 5}
my_set2 = {3, 4, 6, 7, 8}

print(my_set1 | my_set2)  # Объединение
print(my_set1 & my_set2)  # Пересечение
print(my_set1 - my_set2)  # Разность
print(my_set2 - my_set1)  # Разность
print(my_set1 ^ my_set2)  # Симметрическая разность
print(my_set2 ^ my_set1)  # Симметрическая разность

my_set1.add(777)
print(my_set1)