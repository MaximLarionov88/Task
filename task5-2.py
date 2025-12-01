def bin(n):
    if n == 0:
        return "0"
    a = ""
    num = n
    while num > 0:
        a = str(num%2) + a
        num = num // 2
    return a 
n =  int(input())
a = bin(n)
print("Десятичное:"+ str(n))
print("Двоичное:"+a)