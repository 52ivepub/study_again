
# try:
#     number = int(input('Введите число: '))
#     print(10/number)
# # except ZeroDivisionError:
# #     print('на ноль делить нельзя ')
# # except ValueError:
# #     print('только числа')
# except Exception as error:
#     print(f'Вот такая ошибка вылезла {error}')
# else:      # ЕСЛИ КОД ОТРАБОТАЛ НОРМАЛЬНО И НЕ ПОПАЛ В ОШИБКУ
#     print("Ошибка не произошла")
# finally: # ОТРАБОТАЕТ ДАЖЕ ЕСЛИ ПОПАЛ В ОШИБКУ
#     print('Этот текст будет выведен всегда')



# age = int(input())
# if age < 0:
#     raise ValueError("неверно указан возраст")

user = {'name': 'Kirill', 'age': 18}
# print(user['email'])
try:
    print(user['email'])
except Exception as error:
    raise ValueError('Ключа email нет ')
















