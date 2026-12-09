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
        l.append(num)

for j in l:
        if j%5 == 0 and j%7 == 0:
                l2.append(j)

print(f'Numbers Divisible by 5 & 7: {l2}')


#Output:

Enter Number: 84
Enter Number: 25
Enter Number: 35
Enter Number: 70
Enter Number: 05
Numbers Divisible by 5 & 7: [35,70]

____________________________________________________________
#Question: Write a Python Program to Create a Dictionary of Students, Students Name as Key and Marks in 5 Subjects as Values. Find Average Marks of Each Student with Name. Print Maximum and Minimum Marks of Each Student with Name.

std_dict = {}

for i in range(2):
    std_name = input('Enter Student Name: ')
    phy = int(input('Enter Marks in Physics: '))
    chem = int(input('Enter Marks in Chemistry: '))
    math = int(input('Enter Marks in Maths: '))
    cs = int(input('Enter Marks in CS: '))
    eng = int(input('Enter Marks in English: '))
    std_dict[std_name] = [phy, chem, math, cs, eng]

# Calculate average
for i in std_dict:
    marks = std_dict[i]
    avg = sum(marks) / 5
    print(i, "Average: ", avg)

    # Find maximum and minimum
    print("Maximum: ", max(marks))
    print("Minimum: ", min(marks))

#Output:

Enter Student Name: Akaza
Enter Marks in Physics: 90
Enter Marks in Chemistry: 80
Enter Marks in Maths: 80
Enter Marks in CS: 90
Enter Marks in English: 95
Enter Student Name: Muzan
Enter Marks in Physics: 90
Enter Marks in Chemistry: 89
Enter Marks in Maths: 79
Enter Marks in CS: 84
Enter Marks in English: 83
Akaza Average:  87.0
Maximum:  95
Minimum:  80
Muzan Average:  85.0
Maximum:  90
Minimum:  79

____________________________________________________________
#Question: Write a Python Program to Create a Dictionary of Employee Details, Employee ID as Key and Employee Name & Salary as Values. Print the Maximum and Minimum Salary with Employee Name. Update Salary of Each Employee by 5k.

emp_data = {}

for i in range(2):
        emp_id = int(input('Enter Employee ID: '))
        emp_name = input('Enter Employee Name: ')
        emp_sal = int(input('Enter Employee Salary: '))
        emp_data[emp_id] = [emp_name, emp_sal]

max_sal = 0
min_sal = 999999

for i in emp_data:
    name = emp_data[i][0]
    sal = emp_data[i][1]

    print(i, name, "Salary:", sal)

    if sal > max_sal:
        max_sal = sal
        max_name = name

    if sal < min_sal:
        min_sal = sal
        min_name = name

print()
print(f'Maximum Salary: {max_sal}, Employee: {max_name}')
print(f'Minimum Salary: {min_sal}, Employee: {min_name}')

for i in emp_data:
    emp_data[i][1] = emp_data[i][1] + 5000

print()
print("Updated Employee Details:")

for i in emp_data:
    print(i, emp_data[i])


#Output:

Enter Employee ID: 1
Enter Employee Name: Akaza
Enter Employee Salary: 95000
Enter Employee ID: 2
Enter Employee Name: Muzan
Enter Employee Salary: 70000
Akaza Salary: 95000
Muzan Salary: 70000

Maximum Salary: 95000, Employee: Akaza
Minimum Salary: 70000, Employee: Muzan

Updated Employee Details:
['Akaza', 100000]
['Muzan', 75000]

____________________________________________________________
#Question: Write a Python Program to Create a Dictionary named Phone, Username as Key and Phone Number as Value. Enter a Phone Number & check whether it is present in the Dictionary. Add a Contact in the Dictionary. Enter Username and Update His/Her Phone Number. 

phone = {}

for i in range(2):
        username = input('Enter Username: ')
        ph_num = int(input('Enter Phone Number: '))
        phone[username] = ph_num

num = int(input('Enter Phone Number to Check: '))
if num in phone.values():
        print(f'{num} : Exists in Phone! ')
else:
        print(f'{num} : Not Exists in Phone! ')

new_uname = input('Enter Username to Add: ')
new_phnum = int(input('Enter Phone Number to Add: '))
phone[new_uname] = new_phnum

print('Updated Dictionary....')
print(phone)

name = input('Enter Username: ')
edit_phnum = int(input('Enter Updated Phone Number: '))
phone[name] = edit_phnum
print()
print(phone)

#Output:

Enter Username: Akaza
Enter Phone Number: 9090909090
Enter Username: Muzan
Enter Phone Number: 8080808080
Enter Phone Number to Check: 8080
8080 : Not Exists in Phone!
Enter Username to Add: Yorichii
Enter Phone Number to Add: 1431431435
Updated Dictionary....
{'Akaza': 9090909090, 'Muzan': 8080808080, 'Yorichii': 1431431435}
Enter Username: Muzan
Enter Updated Phone Number: 8000800080

{'Akaza': 9090909090, 'Muzan': 8000800080, 'Yorichii': 1431431435}

____________________________________________________________
#Question:


p_d = {}

for i in range(3):
        p_id = int(input('Enter Product ID: '))
        p_name = input('Enter Product Name: ')
        p_price = int(input('Enter Price: '))
        p_d[p_id] = [p_name, p_price]

print()
print('Products Having Price < 1k....')
for i in p_d.values():
        if i[1] < 1000:
                print(i)

#Output:
Enter Product ID: 1
Enter Product Name: Arduino Kit
Enter Price: 25000
Enter Product ID: 2
Enter Product Name: Flipper Zero
Enter Price: 59000
Enter Product ID: 3
Enter Product Name: ESP32
Enter Price: 999

Products Having Price < 1k....
['ESP32', 999]


____________________________________________________________

n_list = {}
for i in range(5):
        name = input('Enter Name: ')
        n_list.append(name)

print()
print('Names Having More Than 5 Characters....')
for i in n_list:
        if len(i) > 5:
                print(i)

#Output:
Enter Name: Giyuu Tomioka
Enter Name: Shinobu Kocho
Enter Name: Sumi
Enter Name: Naho
Enter Name: Kiyo

Names Having More Than 5 Characters....
Giyuu Tomioka
Shinobu Kocho
