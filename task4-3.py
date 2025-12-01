a = int(input())
b = input()
for i in range(a):
    c = " "*(a-i-1)
    lb = b * i
    rb = b * i
    print(c+lb+"||"+rb)
cc = " "*(a-1)
print(cc + "||")