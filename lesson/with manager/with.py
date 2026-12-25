
# file = open('data.txt', 'r', encoding='UTF-8')
# try:
#     print(file.read())
# finally:
#     file.close()

#
# with open('data.txt', 'r') as file:
#     print(file.read())


class FileOpener:
    def __init__(self, file_path: str, mode: str):
        self.file_path = file_path
        self.mode = mode

    def __enter__(self):
        self.file = open(self.file_path, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):  # обязательные параметры __exit__
        # без них не будет работать
        # Если будут ошибки они их покажут
        # print(exc_type, exc_val, exc_tb)
        self.file.close()
        return True


# file_opener = FileOpener('data.txt', 'r')

with FileOpener('data.txt', 'r') as file:
    print(file.read())





























