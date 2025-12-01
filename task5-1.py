def fact_sum(n):
    total = 0
    k = 1
    for i in range(1,n+1):
        k = i * k
        total = total + k
    return total
n = int(input())
a = fact_sum(n)
print(a)
