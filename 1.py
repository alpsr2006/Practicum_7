a = input('Введите список цифр:').split()
b = []
for i in a:
    if 100 <= int(i) < 1000 and int(i) % 17 == 0:
        b.append(i)
print(' '.join(b),len(b))