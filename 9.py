n,k,r = map(int, input('Введите длину нити в 1 день, процент, на который удлиняем нить, максимальную длину: ').split())
days = 1
while n < r:
    n = n + n * (k/100)
    days += 1
print(days)



