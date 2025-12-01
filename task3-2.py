a = input()
i = 0
k = 0
while i < len(a):
    b = int(a[i])
    if b > k:
        k = b 
    i = i + 1
print(k)