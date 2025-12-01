n = int(input())
k=1
c = 0
for i in range(1,n+1):
    k = i * k
    c = c + k
print(c)
