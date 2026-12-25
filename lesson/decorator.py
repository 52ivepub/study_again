import time


def decorator_timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        print(f'start ')

        result = func(*args, **kwargs)

        print(f'время  выполнения   {time.time() - start}')

        return result
    return wrapper

@decorator_timer
def load_file(seconds):
    print('Загружаю какой то файл')
    time.sleep(2)

@decorator_timer
def multiply(a, b):
    print('Считаю....')
    time.sleep(1)
    return a * b


# load = decorator_timer(load_file)



load_file(0.5)
print(multiply(7, 7))
