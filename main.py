from except_lz import bank

def main():
    #попытка открытия нашего файла
    try:

        #вводим названия файла
        name1 = str(input('Введите основной файл: '))
        name2 = str(input('Введите шаблон типов: '))

        #создаём объеты в классе
        file1 = bank(name1)
        file2 = bank(name2)

    #если у нас есть ошибка с открытием файла, то вылетат ошибка
    except Exception:
        print('Попробуйте еще раз')
    
    #если успешно открылось
    else:

        #угадывание столбцов
        while True:
            file1.column()

            #берём любую информацию кроме 1 чтобы выйти
            choose = input('Хотите продолжить? (1 - да): ')
            if choose != '1':
                break

        #остальные два метода            
        file1.column_file(file2)
        file1.cell(file2)

if __name__ == '__main__':
    main()