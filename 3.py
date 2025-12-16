while True:
    a = int(input('Введите число: '))
    i = int(a**0.5)
    if i * i == a:
        print(f'Число {a} - полный квадрат')
        break
    else:
        print("Не полный квадрат. Попробуйте еще раз.")



