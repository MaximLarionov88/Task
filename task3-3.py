import random
a = random.randint(1,10)
b = 3
while b > 0:
    c = int(input(str(4-b)+" попытка, введите число:"))
    if c == a:
        print("Вы угадали!")
        break
    elif c < a:
        print("Загаданное число больше")
    else:
        print("Загаданное число меньше")
    b = b -1
if b  == 0:
    print("Вы проиграли, загаданное число было:", a)