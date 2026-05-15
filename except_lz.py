import pandas as pd
from pandas.errors import EmptyDataError


class bank:

    def __init__(self, name):
        self.name = name

        #пробуем прочитать файл
        try:
            file = pd.read_csv(self.name, encoding='UTF-8-sig')

        #если у нас нет этого файла
        except FileNotFoundError:   

            print(f"Файл '{self.name}' не найден")    
                
        #если у нас нет к нему доступа
        except PermissionError:

            print('Нет доступа в файл')

        #если файл пустой
        except EmptyDataError:
            print('Файл пустой')

        #сохраняем наш метод
        #если бы не использовали 'else', то вылетел бы UnBoundLocal
        else: 
            self.file = file

    #функция для поиска столбцов
    def column(self):

        try:
            column = str(input('Введите название изучаемого столбца: '))
            self.file[column]

        #может быть только одна ошибка: если колонка не найдена
        except KeyError:
            print('Столбец не найден')

        #если у нас есть столбец
        else:
            print('Столбец существует')

    #функция, которая сверяет столбцыс теми, которые должны быть
    def column_file(self, self1: 'bank'):

        #создаём листы с названиями столбцами
        list1 = self.file.columns.tolist()
        list2 = self1.file.columns.tolist()

        #сравниваем
        if list1 == list2:
            print('Столбцы совпадают')
        else:
            print(f'Названия столбцов не совпадают, ожидалось: {list1}, а в файле: {list2}')


    #сравниваем типы данных в 2 файлах
    #второй файл - пример того, что должно быть
    def cell(self, self1: 'bank'):

        #смотрим по столбцам типы данных
        list1 = self.file.iloc[1].apply(type).tolist()
        list2 = self1.file.iloc[1].apply(type).tolist()

        #сравниваем
        if list1 == list2:
            print('Типы данных такие же, как и ожидалось')
        else:
            print(f'Типы данных не совпадают, ожидалось: {list1}, а в файле: {list2}')