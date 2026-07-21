max = 5
total = 0
print('this is calculating the sum of')
print(f'{max} numbers')

for count in range(max):
    number = int(input('Enter a number: '))
    total += number

print(f'The total is {total}')