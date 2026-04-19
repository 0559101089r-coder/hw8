#1
with open('students.txt', 'w') as file:
    students = ['Раяна', 'Фаризат', 'Мухсина', 'Айдеми', 'Сора']
    file.write('\n'.join(students))

with open('students.txt', 'r') as file:
    lines = file.readlines()
    first_name = lines[0].strip()
    last_name = lines[-1].strip()
    print(f'Первое имя: {first_name}')
    print(f'Последнее имя: {last_name}')

with open('students.txt', 'a') as file:
    new_students = ['Мухлиса', 'Асия']
    file.write('\n' + '\n'.join(new_students))

with open('students.txt', 'r') as file:
    print(file.read())

#2

import os

with open('numbers.txt', 'w') as file:
    numbers = input("Введите три числа: ").split()
    file.write('\n'.join(numbers))

with open('numbers.txt', 'r') as file:
    numbers = file.readlines()
    total = sum(map(int, numbers))
    print(f'Сумма чисел: {total}')

os.remove('numbers.txt')