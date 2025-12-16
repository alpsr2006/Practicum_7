a = input('Введите слово: ')
b = ''
for i in range(2,len(a),3):
    b += a[i]
print(b)