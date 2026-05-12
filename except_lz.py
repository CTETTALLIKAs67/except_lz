import pandas as pd
from pandas.errors import EmptyDataError

#чтение и файла и обработка ошибки в том случае, если файл не найден
while True:
    try:
        link = str(input(f'Введите ссылку на файл: \n'))
        file = pd.read_csv(link)

    except FileNotFoundError:
        print('Файл не найден')

    except PermissionError:
        print('Нет доступа к файлу')

    except EmptyDataError:
        print('Файл пустой')
    else:
        break


while True:
    try:
        a = int(input('Хотите проверить наличие столбцов? (1-да,  0-нет): '))
        if a == 0:
            break
        elif a == 1:
            column = str(input('Какой столбец вы хотите изучить: '))
            try:
                column1 = file[column]
            except KeyError:
                print('Столбец не существует')
            else:
                a = int(print('Столбец существует, хотите продолжить? (1-да, 0-нет)'))
                if a == 0:
                    break
                elif a == 1:
                    pass
                else:
                    ValueError
        else:
            raise ValueError
    except ValueError:
        print('Введено неверное значение')


