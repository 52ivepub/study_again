# Типы задач:
# CPU bound процессорные
# вычисления и преобразования
# обработка, фото, видео
# математические вычисления
# шифрование, сжатие, архивация
#
# IO bound ввод-вывод (Асинхронность применима только к ним)
# запрос во внешний мир-ожидание ответа
# запрос к API к БД, работа с файлами
import asyncio
import time


async def fetch_data(seconds):
    print(f'начинаем запрос на {seconds}')
    await asyncio.to_thread(time.sleep, seconds)
    print(f'Запрос на {seconds} прошел успешно')



async def main():
    start = time.perf_counter()

    await asyncio.gather(fetch_data(2), fetch_data(4))
    print(f'Time {time.perf_counter() - start}')


asyncio.run(main())

































