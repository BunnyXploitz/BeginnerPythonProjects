____________________________________________________________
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

____________________________________________________________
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

___________________________________________________________
#Question: Write a Python Program to Create a Mixed List of Number & Names. Then Create another List from the Mixed List which contains double of the Number from the List. 


l = []
l2 = []

for i in range(5):
        inpt = input('Enter Name/Number: ')
        l.append(inpt)

for i in l:
        if i.isdigit() == True:
                a = 2 * int(i)
                l2.append(a)

print(f'Doubled List: {l2}')


#Output:

Enter Name/Number: Amane
Enter Name/Number: Kagaya
Enter Name/Number: 05
Enter Name/Number: 25
Enter Name/Number: 84
Doubled List: [10, 50, 168]

___________________________________________________________
#Question: Write a Python Program to Create a List of Names & Print those Names which contains Vowels at the Last. 


name_list = []
n_list = []

for i in range(5):
        name = input('Enter Name: ')
        name_list.append(name)

for i in name_list:
        if i[-1] in 'AEIOUaeiou':
                n_list.append(i)

print(f'Names Ending with Vowels: {n_list}')


#Output:

Enter Name: Akaza
Enter Name: Muzan
Enter Name: Amane
Enter Name: Giyuu
Enter Name: Shinobu
Names Ending with Vowels: ['Akaza', 'Amane', 'Giyuu', 'Shinobu']

____________________________________________________________
#Question: Write a Python Program to Create a List of Numbers & Print those which are Divisible by 5 & 7 both. 

l = []
l2 = []

for i in range(5):
        num = int(input('Enter Number: '))
        l.append(i)

for j in l:
        if j%5 == 0 and j%7 == 0:
                l2.append(j)

print(f'Numbers Divisible by 5 & 7: {l2}')


#Output:

Enter Number: 100
Enter Number: 25
Enter Number: 35
Enter Number: 70
Enter Number: 05
Numbers Divisible by 5 & 7: [35,70]

