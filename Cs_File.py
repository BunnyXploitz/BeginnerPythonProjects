#Question: Write a Python Program to create a List of Numbers & Enter a Number & Check if it is present in the List or Not.


l = []      #Empty List

for i in range(5):
        num = int(input('Enter Number: '))
        l.append(num)

num2check = int(input('Enter Number To Check: '))

if num2check in l:
        print(f'{num2check} : Present in the List! ')
else:
        print(f'{num2check} : Not Present in the List! ')


#Output:

Enter Number: 05
Enter Number: 25
Enter Number: 84
Enter Number: 8264
Enter Number: 143
Enter Number To Check: 05
05 : Present in the List!

_______________________________________________________
#Question: Write a Python Program to Create a List of 5 Students Name. Print Those Names Starting with A. 

name_list = []   #Empty List to Store Names
a_name = []   #List of Names Starting with A

for i in range(5):
        name = input('Enter Student Name: ')
        name_list.append(name)

for i in name_list:
        if i[0] == 'A' or i[0] == 'a':
                a_name.append(i)

print(f'Names Starting with A: {a_name}')


#Output:

Enter Student Name: Lady Amane
Enter Student Name: Akaza
Enter Student Name: Tanjiro
Enter Student Name: Giyuu
Enter Student Name: Amane
Names Starting with A: ['Akaza', 'Amane']

_____________________________________________________