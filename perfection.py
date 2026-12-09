def is_perfect_number(n): #первая функция которая сравнивает число и сумму его делителей
    def deliteli(n, a = 1): #вторая функция которая считает сумму делителей числа
        if a > n//2: #условие остановки рекурсии
            return 0
        else:
            if n % a == 0: #шаг рекурсии
                return a + deliteli(n,a+1)
            else: 
                return 0 + deliteli(n,a+1)
    if n<2: #необходимое условие
        return False
    if n == deliteli(n): #проверка на совершенность  # noqa: SIM103 #эта штука перестала мой код светиться желтым
        return True
    else:
        return False
n = int(input('Введите число: ')) #ввод данных
print(is_perfect_number(n)) #вывод данных