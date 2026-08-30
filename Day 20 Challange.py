                            #  100 Days Python Challange 
                        # Day Twenty (20) Python 25 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role

'''1- Walrus Operator 
:= use karke user se number lo aur same expression mein check karo ke number 10 se greater hai ya nahi.'''
# Problem 1 

if (n := int(input("Enter a Number: "))) > 10:
    print(f"{n} is Greater Than 10")
else:
    print(f"{n} Is not Greater Than 10")


'''2- Walrus Operator
Walrus operator use karke user se ek string input lo aur uski length check karo.
Output: Your text has 8 characters. '''
#Problem 2

if (user := input("Enter Your Name: ")):
    print(f"Your Name has {len(user)} characters")


'''3- Type Hints Ek function calculate_area(length, width) banao.
length aur width → float
Return type → float
Rectangle ka area return karo.'''
# Problem 3

def calculate_area(length: float, width: float)  ->float:
    area = length * width
    return area

# Testing 
check = calculate_area(7.8,9.9)
print(f"The Area of Rectangle is {check}")



'''4 — Match-Case Calculator
match-case use karke calculator banao jo support kare:
+ - * / User se a, operation, b lo aur result print karo.'''
# Problem 4

a = int(input("Enter Number 1: "))
operation = input("Enter Operator: ")
b = int(input("Enter Number 2: "))

match operation:
    case "+":
        result = a + b
    case "-":
        result = a - b
    case "*":
        result = a * b
    case "/":
        result = a / b
    case _:
        result = "Invalid Operator"

print(f"The Result of {a} {operation} {b} is {result}")


'''5- Match-Case Day Finder
User se 1–7 tak number lo aur match-case se day print karo.
1 → Monday
2 → Tuesday
...
7 → Sunday
Invalid number par:
Invalid Day'''
# Problem 5 

day_num = int(input("Enter Day Number: "))

match day_num:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid Day")


'''6- Match-Case Menu Ek menu banao:
1. Add Student
2. View Students
3. Delete Student
4. Exit
User ke choice ke according match-case se appropriate message print karo.'''
#Problem 6 

print(f"1. Add Student\n2. View Students\n3. Delete Student \n4. Exit")

choice = int(input("Enter Option Number: "))

match choice:
    case 1:
        print("Add Student Option Selected")
    case 2:
        print("View Students option selected")
    case 3:
        print("Delete Student Option Selected")
    case 4:
        print("Exit")
    case _:
        print("Invalid Choice")


'''7- Safe Integer Input : User se number lo.
Agar user integer ke bajaye text enter kare to ValueError handle karo.
Output:
Invalid input! Please enter a number.'''
# Problem 7 

try:
    num = int(input("Enter a Number: "))
    print(f"You Entered: {num}")
except ValueError:
    print("Invalid Input! Please Enter a Number")


'''8- Division Exception
Do numbers input lo aur division perform karo.
Handle:
ValueError and ZeroDivisionError'''
# Problem 8 

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
    result = a / b 
    print(f"Result is {result}")
except ValueError:
    print("Inavlid Input! Enter A Number")
except ZeroDivisionError:
    print("Can't Divide By Zero")


'''9- List Index Exception
List: numbers = [10, 20, 30, 40, 50]
User se index lo aur element print karo.
IndexError handle karo.'''
# Problem 9

number_list = [10, 20, 30, 40, 50 ]

try:
    index = int(input("Enter Index Number: "))
    print (number_list[index])
except IndexError:
    print("Index Not Found or Out of Range")



'''10 - Dictionary Exception
Dictionary: student = {
    "name": "Shanzail",
    "age": 21,
    "city": "Pakistan"
}
User se key lo aur value print karo.
Agar key exist nahi karti to KeyError handle karo.'''
# Problem 10

student = {
    "Name" : "Dev_Shanzail",
    "Age" : 22,
    "City" : "Hyderabad",
    "Country" : "Pakistan",
    "Role" : "Backed Developer"
}

try:
    key = input("Enter Key to Search: ")
    print(student[key])
except KeyError:
    print("Sorry, this key is not present in dict")



'''11- Multiple Exceptions Ek program banao jo: user se two numbers le divide kare
Handle:
ValueError
ZeroDivisionError
Aur dono ke liye different messages print karo.'''
# Problem 11 

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
    result = a / b
    print(f"{a} is Divide by {b} is {result}")

except ValueError:
    print("Error : Please Enter a Valid Numeric Values Only")
except ZeroDivisionError:
    print("Error: Division by Zero is not allowed")



'''12- Exception Handling Function
Function banao: def safe_divide(a, b):
Function division return kare.
Agar b = 0 ho to exception handle karke suitable message return karo'''
#Problem 12

def safe_divide(a : int, b : int) -> float:
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide By Zero"
    
# Testing 
print(safe_divide(10, 5))
print(safe_divide(10, 0))



'''13- Raise Age Error User se age lo. Agar age negative ho: 
raise ValueError("Age cannot be negative") , Agar valid ho to age print karo.'''
# Problem 13

try:
    age = int(input("Enter your Age: "))
    if age < 0:
        raise ValueError("Age cannot be Negative")
    else:
        print(f"Your Age is: {age}")

except ValueError as e :
    print(e)



'''14- Raise Marks Error
Function: def check_marks(marks):
Rules:
Marks < 0 → raise ValueError
Marks > 100 → raise ValueError
Otherwise → "Valid Marks"'''
# Problem 14

def check_marks(marks):
    if marks < 0:
        raise ValueError("Marks cannot be Negative")
    elif marks > 100:
        raise ValueError("Marks cannot be Greater than 100")
    else:
        return "Valid Marks"
    
# testing (with try- except kiuke function error raise karskata hay)
try:
    result = check_marks(98)
    print(result)

except ValueError as e:
    print(e)



'''15- Raise Password Error
Function: def check_password(password):
Agar password ki length 8 se kam ho:
raise ValueError(...)
Warna: Password is valid'''
# Problem 15

def check_password(password):
    if len(password) < 8:
        raise ValueError("Password must be at least 8 Characters Long")
    else:
        return "Password is Valid"

# Testing 
try:
    result = check_password("Shanzai")
    print(result)

except ValueError as e:
    print(e)



'''16- Try-Else Calculator User se two numbers lo.
try mein division karo.
Error aaye → except
Error na aaye → else mein result print karo.'''
# Problem 16

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
    result = a / b 
except ValueError:
    print("Invalid input! Please enter numbers")

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print(f"Result is {result}")



'''17- Try-Else Integer Conversion User se input lo aur integer mein convert karo.
Use: try / except / else
Agar conversion successful ho to else mein: Successfully converted! print karo.'''
#Problem 17

try:
    num = int(input("Enter a number: "))

except ValueError:
    print ("Invalid input! Conversion failed.")

else:
    print ("Successfully converted!")



'''18- Try-Finally File test.txt ko read karo using:
try:
finally:
Chahe error aaye ya na aaye, finally mein: Program finished. print hona chahiye.'''
# Problem 18

try:
    with open ("test.txt", "r") as f:
        content = f.read()
        print(content)
    
finally:
    print("Program Finished")



'''19- Try-Finally Division Two numbers lo aur division perform karo.
finally mein hamesha: Calculation completed. print karo.'''
# Problem 19

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
    result = a / b 
    print(f"Result is {result}")

except ZeroDivisionError:
    print("cannot divide by Zero")

except ValueError:
    print("Please Enter Number Only")

finally:
    print("Calculation completed")



'''20- Main Function Ek function banao: def main():
Iske andar program ka main code rakho.
Phir: 
if __name__ == "__main__":
    main()
use karo.'''
# Problem 20

def main():
    print("Welcome to the Progarm")
    a = int(input("Enter a Number: "))
    b = int(input("Enter aother Number: "))
    print(f"Sum: {a + b}")

if __name__ == "__main__":
    main()



'''21- Global Counter
Global variable:
counter = 0
Function increment() banao jo global keyword use karke counter ko 1 se increase kare.
Function ko 3 times call karo.
Expected: 3'''
# Problem 21 

counter = 0  # Global Variable 

def increment():
    global counter
    counter = counter + 1

# testing 
increment()
increment()
increment()
print(counter)



'''22- Enumerate Students
List: students = ["Ali", "Ahmed", "Shanzail", "Yahya"]
enumerate() use karke print karo:
1. Ali
2. Ahmed
3. Shanzail
4. Yahya'''
# Problem 22

students = ["Ali", "Ahmed", "Shanzail", "Yahya"]

for num, name in enumerate(students, start=1):
    print(f"{num}. {name}")




'''23- Enumerate Marks
List: marks = [76, 89, 54, 92, 68]
enumerate() use karke har subject ka number aur marks print karo:
Subject 1: 76
Subject 2: 89 .... '''
# Problem 23 

marks = [76, 89, 54, 92, 68]

for num, mark in enumerate(marks, start=1):
    print(f"Subjects {num}: {mark}")



'''24- List Comprehension Practice
Ek list: numbers = [1,2,3,4,5,6,7,8,9,10]
List comprehension use karke sirf even numbers ke squares ki new list banao.
Expected: [4, 16, 36, 64, 100]'''
# Problem 24 

numbers = [1,2,3,4,5,6,7,8,9,10]

result = [num ** 2 for num in numbers if num % 2 == 0]

print (result)



# ⭐ 25 FINAL CHALLENGE — Student Management System
'''Ek Student Management System banao jo tumhare previous OOP/File Handling project se thora advanced ho.
Class:
Student

Attributes:
name
roll_number
marks
Methods:
calculate_total()
calculate_average()
grade()
display()
Program mein ye topics MUST use karo:
✅ Type Hints
✅ Match-Case
✅ Exception Handling
✅ raise
✅ Try-Else
✅ Try-Finally
✅ __name__ == "__main__"
✅ Global variable
✅ enumerate()
✅ List Comprehension
✅ OOP
✅ Functions
✅ Lists
✅ Conditions
✅ Loops
Menu:
========== STUDENT MANAGEMENT ==========
1. Add Student
2. Show Students
3. Search Student
4. Show Top Student
5. Exit
=========================================

Requirements:
Add Student
Name input lo
Roll number input lo
5 marks input lo
Invalid marks par raise ValueError use karo.
try/except se error handle karo.

Show Students
enumerate() use karke students display karo.

Search Student
Roll number se student search karo.
Invalid input handle karo.

Show Top Student
List comprehension ka use kisi meaningful jagah par karo.
Highest average wala student find karo.

Menu
match-case use karo.

Main
Program ko main() function mein rakho.
if __name__ == "__main__": use karo.

Finally
Program end hone par finally se message print karo:
Thank you for using Student Management System!'''


# Problem 25
class Student():
    def __init__(self, name: str, roll_no: int, marks: list):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def calculate_total(self) ->float:
        return sum(self.marks)
    
    def calculate_average(self) ->float:
        return self.calculate_total() / len(self.marks)
    
    def garde(self) ->str:
        avg = self.calculate_average()

        match avg:
            case avg if avg >= 90:
                return "A+"
            case avg if avg >= 80:
                return "A"
            case avg if avg >= 70:
                return "B"
            case avg if avg >= 60:
                return "C"
            case avg if avg >= 50:
                return "D"
            case _:
                return "Fail"
            
    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll_Num: {self.roll_no}")
        print(f"Marks: {self.marks}")
        print(f"Total: {self.calculate_total()}")
        print(f"Average: {self.calculate_average()}")
        print(f"Grade: {self.garde()}")


student = [] # Global List , Saray Objects Store karne ke liye

def add_student():
    global student

    try:
        name = input("Enter Name: ")
        roll_no = int(input("Enter Roll_Number: "))

        marks = []
        for i in range(1, 6):
            mark = int(input(f"Enter Marks {i}: "))
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be Between 0 to 100")
            marks.append(mark)

        new_student = Student(name, roll_no, marks)
        student.append(new_student)
        

    except ValueError as e:
        print(f"Error: {e}")

    else:
        print("Student Added Successfully!")


def show_student():
    global student

    if len(student) == 0:
        print("No Students Added yet")
    else:
        for num, s in enumerate(student, start=1):
            print(f"Student {num}")
            s.display()


def search_student():
    global student

    try:
        search_roll = int(input("Enter Roll_Number to Search: "))

        found = False
        for s in student:
            if s.roll_no == search_roll:
                s.display()
                found = True
                break
        
        if found == False:
            print("Student Not Found")
    except ValueError:
        print("Invalid input! Please enter a valid roll number")

def show_top_student():
    global student

    if len(student) == 0:
        print("No Students to compare")
    else:
        averages = [s.calculate_average() for s in student] # List Comprehension

        highest_avg = max(averages)

        for s in student:
            if s.calculate_average() == highest_avg:
                print("Top Student")
                s.display()
                break

def menu():
    print("========== STUDENT MANAGEMENT ==========")
    print("1. Add Student")
    print("2. Show Student")
    print("3. Search Student")
    print("4. Show Top Student")
    print("5. Exit")
    print("=========================================")

def main():
    try:
        while True:
            menu()
            choice = int(input("Enter Your Choice: "))

            match choice:
                case 1:
                    add_student()
                case 2:
                    show_student()
                case 3:
                    search_student()
                case 4:
                    show_top_student()
                case 5:
                    print("Exiting...")
                    break

                case _:
                    print("Invalid Choice")
    except ValueError:
        print("Please enter a valid number")

    finally:
        print("Thank you for using Student Management System!")

if __name__ == "__main__":
    main()
                    


# TimeTaken = 205Mint
# 🏆 Final Verdict
# Day 20: 9/10 ⭐
# Strong points:
# ✅ Concepts samajh aa rahe hain
# ✅ Khud logic likh rahe ho
# ✅ OOP + newer Python features combine kar rahe ho
# ✅ Error handling samajh aa rahi hai
# ✅ Final projects increasingly structured ho rahe hain


# ⭐ Overall Rating: 9/10
# Day 20 kaafi strong tha. Especially final Student Management System mein tumne ek saath bohat saare concepts combine kiye. Ye ab simple practice nahi rahi — tum actual program structure ki taraf ja rahe ho.