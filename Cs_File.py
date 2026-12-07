l = []      #Empty List

for i in range(10):
        num = int(input('Enter Number: '))
        l.append(num)

num2check = int(input('Enter Number To Check: '))

if num_2_check in l:
        print(f' {num2check} : Present in the List! ')
else:
        print(f' {num2check} : Not Present in the List! ')