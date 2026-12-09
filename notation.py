def convert_to_base(c, s): #объявляем функцию
    list = '0123456789ABCDEF' #строчка из которой берем символы
    if c < s: #условие перевода по алгоритму
        return list[(c%s)] #стоп рекурсии
    else:
        return convert_to_base(c // s, s) + list[(c%s)] #шаг рекурсии
c = int(input("Введите число: ")) #ввод данных
s = int(input("Введите систему счисления: ")) #ввод данных
print("Число в вашей системе счисления: ", convert_to_base(c, s)) #вывод данных