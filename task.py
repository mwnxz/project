print('Добро пожаловать в калькулятор!')
print('Доступные операции:')
print('a. Арифметические операторы: +, -, *, /, //, %, **')
print('b. Операторы сравнения: ==, !=, >, <, >=, <=')
print('c. Логические операторы: and, or, not')
print('d. Побитовые операторы: &, |, ^, ~, <<, >>')
print('e. Операторы принадлежности: in, not in')
print('f. Операторы тождественности: is, is not')

d = input('Введите действие')
if d == '+':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a+b)
elif d == '-':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a-b)
elif d == '*':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a*b)
elif d == '/':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))  
    if b != 0:     
        print(a/b)
    else: 
        print('На ноль делить нельзя!')
elif d == '//':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))  
    if b != 0:          
        print(a//b)
    else:
        print('На ноль делить нельзя!')
elif d == '%':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a%b)
elif d == '**':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a**b)

elif d == '==':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a==b)
elif d == '!=':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a!=b)
elif d == '>':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a>b)
elif d == '<':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a<b)
elif d == '>=':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a>=b)
elif d == '<=':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a<=b)

elif d == "and":
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(bool (a) and bool (b))
elif d == "or":
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(bool (a) or bool (b))
elif d == "not":
    a = float(input('Введите число'))
    print(not a)

elif d == '&':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a&b)
elif d == '|':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a|b)
elif d == "^":
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a ^ b)
elif d == '~':
    a = float(input('Введите число'))
    print( ~a)
elif d == '<<':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a<<b) 
elif d == '>>':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    print(a>>b)

elif d == 'in':
    s = input("Введите числа через пробел: ").split()
    s = [int(n) for n in s]
    b = int(input("Введите число, которое нужно проверить: "))
    if b in s:
        print(f"Число {b} есть в списке")
    else:
        print(f"Числа {b} нет в списке")
elif d == 'not in':
    s = input("Введите числа через пробел: ").split()
    s = [int(n) for n in s]
    b = int(input("Введите число, которое нужно проверить: "))
    if b not in s:
        print(f"Числа {b} нет в списке")
    else:
        print(f"Число {b} есть в списке")

elif d == 'is' or d == 'is not':
    a = float(input('Введите первое число'))
    b = float(input('Введите второе число'))
    if d == 'is':
        print(a is b)
    else:
        print(a is not b)

else:
    print('Такой операции нет')