def convert_to_base(c, s):
    list = '0123456789ABCDEF'
    if c < s:
        return list[(c%s)]
    else:
        return convert_to_base(c // s, s) + list[(c%s)]
c = int(input("Введите число: "))
s = int(input("Введите систему счисления: "))
print("Число в вашей системе счисления: ", convert_to_base(c, s))