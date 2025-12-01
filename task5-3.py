def triangle(base, h):
    return base*h*0.5
def circle(r):
    return 3.14*r*r
def rectangle(a, b):
    return a*b
print("Какую площадь посчитать?")
print("1 - прямоугольник")
print("2 - круг")
print("3 - треугольник")
n = input()
if n == "1":
    a =  float(input("Введите длину:"))
    b =  float(input("Введите ширину:"))
    res = rectangle(a,b)
    print("Площадь:"+str(res))
elif n == "2":
    r = float(input("Введите радиус:"))
    res = circle(r)
    print("Площадь:"+str(res))
elif n == "3":
    base = float(input("Введите основание:"))
    h = float(input("Введите высоту:"))
    res = triangle(base,h)
    print("Площадь:"+str(res))
else:
    print("Ошибка ввода")
