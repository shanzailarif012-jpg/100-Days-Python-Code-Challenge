                            #  100 Days Python Challange 
                        # Day Nineteen(19) Python 25 Questions 
                # From Day 1 to Day 18 All Topics Covered Practice 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role
print("\t\t\t\tFrom Day 1 to Day 18 All Topics Covered Practice")

#1 User se 3 numbers lo aur function ke baghair largest number find karo.

a = int(input("Enter Num1: "))
b = int(input("Enter Num2: "))
c = int(input("Enter Num3: "))

maximum = max(a,b,c)
print(f"The Max Num is {maximum}")



#2 User se ek number lo aur check karo:  Positive Negative Zero

user_num = int(input("Enter Num: "))

if user_num>0:
    print(f"The Number Enter is {user_num} is Positive")
elif user_num<0:
    print(f"The Number Enter is {user_num} is Negative")
else:
    print(f"The Number Enter is {user_num} is Zero")



'''#3 User se marks lo aur if/elif/else se grade calculate karo: 
90+ = A+
80+ = A
70+ = B
60+ = C
40+ = D
Below 40 = F'''
# Problem 3
marks = []

m1 = int(input("Enter Marks1: "))
marks.append(m1)

m2 = int(input("Enter Marks2: "))
marks.append(m2)

m3 = int(input("Enter Marks3: "))
marks.append(m3)

m4 = int(input("Enter Marks4: "))
marks.append(m4)

m5 = int(input("Enter Marks5: "))
marks.append(m5)

average = (m1+ m2+ m3+ m4+ m5) / 5

if average>=90:
    grade = "A+"
elif average >=80:
    grade = "A"
elif average >=70:
    grade = "B"
elif average >=60:
    grade = "C"
elif average >=50:
    grade = "D"
else:
    grade = "F Fail"

print(m1,m2,m3,m4,m5)
print(average)
print(f"The Grade is {grade}")


#4 for loop use karke 1 se 100 tak sirf even numbers print karo.

for i in range(1,101):
    if i % 2==0:
        print(f"{i}")


#5 while loop use karke 10 se 1 tak countdown print karo.

i = 10

while i>=1:
    print(i)
    i -=1


#6 1 se n tak numbers ka sum calculate karo.

n = int(input("Enter Number: "))

total = 0
for i in range(1 , n+1):
    total = total + i 
print(f"Total of Numbers From 1 to n is {total}")



#7 Ek number ka multiplication table 1–10 print karo

n = int(input("Enter Num For Multiplication: "))

for i in range(1,11):
    print(f"{n} * {i} = {n*i}")



'''#8 Ek list mein numbers diye gaye hain. Loop use karke:
Total
Largest
Smallest
find karo. sum(), max(), min() use nahi karna'''

#Problem 8
Num_List = [50,45,78,99,10]

total = 0
largest = Num_List[0]
smallest = Num_List[0]

for i in Num_List:
    total = total + i

    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print(total,largest,smallest)


#9 Ek list mein se sirf even numbers ki new list banao.

# Original List of Numbers
Original_List = []

for i in range(1,101): # Set Range From 1 to 100
    Original_List.append(i)

# Even Num List
Even_Num_List = []
for num in Original_List:
    if num % 2 == 0:
        Even_Num_List.append(num)

print(Even_Num_List)


'''#10. Ek string mein:
vowels
consonants
digits
spaces
count karo.'''

# Problem 10
statement = input("Enter Statement to Check and Counts: ")

vowels_count = 0
constant_count = 0
digits_count = 0
spaces_count = 0

for char in statement:
    # if char == " ":
    if char.isspace():
        spaces_count = spaces_count + 1

    elif char.isdigit():
        digits_count = digits_count + 1

    elif char.isalpha():
        if char.lower() in "aeiou":
            vowels_count = vowels_count + 1
        else:
            constant_count = constant_count + 1

print(f"Total Vowels in Statement is {vowels_count}\nTotal Constant in Statement is {constant_count}\nTotal Digits in Statement is {digits_count}\nTotal Spaces in Statement is {spaces_count}")



# 11 Ek string ko reverse karo aur check karo ke wo palindrome hai ya nahi.

string = input("Enter String: ")

reversed_string = string[::-1]  # Ye String ko Reverse karai ga 

# print(reversed_string)

if string == reversed_string:
    print("This is Palindrome String")
else:
    print("This is not a Palindrome String")



'''#12 Function calculate(numbers) banao jo return kare:
Total
Average
Maximum
Minimum'''

# Problem 12 
numbers = [45,50,67,50,76]
def calculate(numbers):

    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    return total,average,maximum,minimum

result = calculate(numbers)
print(result)


#13 FUNCTION count_numbers(numbers):
'''# Even/Odd check (separate check, na ki elif ki chain mein)
        IF num % 2 == 0:
            even_count += 1
        ELSE:
            odd_count += 1
    RETURN positive_count, negative_count, zero_count, even_count, odd_count'''

# Problem 13
def count_numbers(numbers):
    positive_count = 0
    negative_count = 0
    zero_count = 0
    even_count = 0
    odd_count = 0

    for num in numbers:    
        # Postive/Negative/Zero Number Check Count
        if num >0:
            positive_count += 1
        elif num <0:
            negative_count += 1
        else:
            zero_count += 1

        # Even/Odd Number Check Count

        if num % 2 == 0:
            even_count +=1 
        else:
            odd_count += 1

    return positive_count , negative_count , zero_count , even_count , odd_count

result = count_numbers([87,98,-0,0,-76,7])
print(result)


# 14. Function calculator(a, operation, b) banao jo perform kare: + - * / % **

def calculator(a,operation,b):
    if operation == "+":
        result = a + b

    elif operation == "-":
        result = a - b 

    elif operation == "*":
        result = a * b 

    elif operation == "/":
        result = a / b 

    elif operation == "%":
        result = a % b 

    elif operation == "**":
        result = a ** b 

    else:
        result = "Invalid Operation"
    
    return result

r1 = calculator(6,"+",8)
r2 = calculator(10,"-",8)
r3 = calculator(6,"*",8)
r4 = calculator(72,"/",8)
r5 = calculator(150,"%",8)
r6 = calculator(3,"**",2)

# Calling All Results
print(f"Addition {r1}")
print(f"Subtraction {r2}")
print(f"Multiplication {r3}")
print(f"Division {r4}")
print(f"Modulus {r5}")
print(f"Sqaure {r6}")



#15 Recursion use karke 1 se n tak ka sum calculate karo.

def sum_recursive(n):
    if n == 0:
        return 0
    else:
        return n + sum_recursive(n - 1)
    
result = sum_recursive(8)
print(result)


#16 Recursion use karke number ka factorial calculate karo.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
result = factorial(7)
print(result)


# 17 Recursion use karke string reverse karo.
def reverse_string(user):
    if len(user) <= 1:
        return user
    else:
        return reverse_string (user[1:]) + user[0]
    
result = reverse_string("Hey iam ")
print(result)



#18 Recursion use karke list ke elements ka total calculate karo

def list_total(n):
    if len(n) == 0: # For Empty List
        return 0
    else:
        return n[0] + list_total(n[1:])
    
result = list_total([70,30,50,25,25])
print(result)



#19 Recursion use karke check karo ke string palindrome hai ya nahi.

def is_palindrome(statement):
    if len(statement) <= 1:  # Base Case
        return True
    
    elif statement[0] != statement[-1]: # First And Last Element Not Matched
        return False
    
    else:
        return is_palindrome(statement[1:-1]) # Middle Part check (recursive)
    
check = is_palindrome("shasha")
print(check)




'''# 20. student.txt file create karo aur usme:
Name
Age
Marks
write karo.
Phir file read karke display karo.'''

# Problem 20 
with open ("student.txt" , "w") as f:
    f.write ("Name: Shanzail\n")
    f.write ("Age: 22\n")
    f.write ("Marks: 980\n")
    f.write ("Language: Python\n")

with open ("student.txt" , "r") as f:
    content = f.read()
    print(content)


'''#21 Ek file read karo aur calculate karo:
Characters
Words
Lines
Digits
Spaces'''

#Problem 21
with open ("student.txt" , "r") as f:
    content = f.read()

# Count_Characters
total_characters = len(content)

# Count_Words
words = content.split() # Spaces Check karke newline pay break krta hay words ko 
total_words = len(words)

# Count_Lines
lines = content.split('\n')  # File.Readlines()
total_lines = len(lines)

# Digit and Spaces   (Loop on Characters)
digits_count = 0
spaces_count = 0

for char in content:
    if char.isdigit():
        digits_count +=1

    if char.isspace():
        spaces_count +=1 
    
print(total_characters, total_words, total_lines, digits_count, spaces_count)



#22 File mein "Python" kitni baar appear hota hai count karo aur "Python" ko "Programming" se replace karo.

with open ("student.txt", "r") as f:
    content = f.read()

# Count_(Python)
count = content.count("Python")
print(count)

# Replace "Python" With "Programming"
new_content = content.replace("Python" , "Programming")

with open ("student.txt" , "w") as f:
    f.write(new_content)



'''#23 Class BankAccount banao.
Attributes:
name
account_number
balance
Methods:
deposit()
withdraw()
show_balance()
Withdraw sirf tab ho jab balance sufficient ho.'''

# Problem 23
class BankAccount:
    def __init__(self,name, acc_num, balance):
        self.name = name
        self.acc_num = acc_num
        self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount
        print ("Deposited Successfully")

    def withdraw(self, amount):
        if amount <= self.balance:   # Condition for Sufficient check Balance
            self.balance = self.balance - amount 
            print("Withdraw Successful")

        else:
            print("Opps InSufficient Balance")

    def show_balance(self):
        print (self.name , self.acc_num , self.balance)

# Testing Result 

account = BankAccount("Shanzail","0001",150000)
account.deposit(50000)
# account.withdraw(500000) # Check Error of insufficient balance 
account.show_balance()



#24 Classes banao:
'''Person
   ↓
Employee
   ↓
Manager
Har class ka apna attribute ho.
Use:
__init__()
super()
Method Overriding
Aur Manager ka complete information display karo.'''

# Problem 24
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def role(self):                 # Method Overriding Hoga 
        return "Iam a Person"
    
class Employee(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age)
        self.employee_id = employee_id

    def role(self):                     # New Override
        return "Iam an Employee" 


class Manager(Employee):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age, employee_id)
        self.department = department

    def role(self):             # New Override
        return "Iam a Manager"
    
    def display(self):
        print(self.name , self.age, self.employee_id, self.department)
        print(self.role())     # Last Chlid Manager Wala "Role Override Hoke Run Hoga"

# Testing check results

c1 = Manager("Kamran Khan", 27, "E001", "Sales Manager")
c1.display()


#25 25. Final Challenge — Complete Python System
'''Student Management System
Program mein ye concepts use karo:
Variables
Input
Conditions
Loops
Lists
Strings
Functions
Recursion
File Handling
OOP
Inheritance

Classes:
Person
   ↓
Student
   ↓
TopStudent
Student ke paas:
Name
Roll Number
5 Marks

Methods:
calculate_total()
calculate_average()
highest_marks()
lowest_marks()
grade()
result()
display()
File Handling:
Student ka final report student_report.txt mein save karo.

Recursion:
Total marks ya highest marks mein se kam az kam ek calculation recursion se karo.

Inheritance:
Student ko Person se inherit karo aur TopStudent ko Student se.

Output:
========== STUDENT REPORT ==========
Name:
Roll Number:
Marks:
Total:
Average:
Highest:
Lowest:
Grade:
Result:
========== FILE SAVED ==========
================================='''

# Problem 25 

                       # Student Management System
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, roll_num, marks):
        super().__init__(name)
        self.roll_num = roll_num
        self.marks = marks          # List of 5 Marks

    def calculate_total(self):
        return recursive_sum(self.marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.marks)
    
    def highest_marks(self):
        return max(self.marks) 
    
    def lowest_marks(self):
        return min(self.marks)
    
    def grade(self):
        avg = self.calculate_average()
        if avg >= 90: 
            return "A+"

        elif avg >= 80:
            return "A"

        elif avg >= 70:
            return "B"

        elif avg >= 60:
            return "C"

        elif avg >= 40:
            return "D"

        else:
            return "F"
        
    def result(self):
        if self.calculate_average() >= 40:
            return "PASS"
        else:
            return "FAIl"
        
class TopStudent(Student):
    def __init__(self, name, roll_num, marks):
        super().__init__(name, roll_num, marks)

    def display(self):
        report = f"""========== STUDENT REPORT ==========
Name: {self.name}
Roll Number: {self.roll_num}
Marks: {self.marks}
Total: {self.calculate_total()}
Average: {self.calculate_average()}
Highest: {self.highest_marks()}
Lowest: {self.lowest_marks()}
Grade: {self.grade()}
Result: {self.result()}
=================================="""
        print(report)

        with open ("student_report.txt" , "w") as f:
         f.write(report)

        print("========== FILE SAVED ==========")

def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    
    else: 
        return numbers[0] + recursive_sum(numbers[1:])

# Testing Final Check Result 
s = TopStudent("Yahya","R-1" , [76, 65, 34, 56, 49])
s.display()



# TimeTaken = 220Mint
# Day 19: 8.5/10 — Very Good Progress 🔥





