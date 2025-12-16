n = int(input(': '))
a = []
for i in range(1,n+1):
    if i**3 <= n:
        a.append(i**3)
print(' '.join(map(str, a)))

