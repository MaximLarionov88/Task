a = input("Введите температуру (пример: 10C или 77F): ")
b = a[-1]
c = int(a[:-1])
if b == "c" or b == "C":
    print((c*9/5)+32,"F")
if b == "f" or b == "F":
    print((c-32)*5/9,"C")

