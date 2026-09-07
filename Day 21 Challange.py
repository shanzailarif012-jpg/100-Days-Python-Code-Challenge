                        #  100 Days Python Challange 
                        # Day Twenty One (21) Python 25 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role


# 1. Walrus operator use karke user se number lo aur check karo ke number even ya odd hai.
# Problem 1

if (num := int(input("Enter a Number: ")))  % 2 == 0:
    print(f"{num} is Even Number")
else:
    print(f"{num} is Odd Number")


# 2. Walrus operator use karke user se naam lo aur agar naam empty nahi hai to print karo:
# Problem 2

if (name := input("Enter Your Name: ")):   # Non- empty check automatically
    print(f"Welcome, {name}!")
else:
    print("Sorry, name cannot be empty")


'''3. Walrus operator use karke ek list ki length calculate karo 
aur same condition mein check karo ke list mein 5 se zyada elements hain ya nahi'''
# Problem 3 

numbers = [1, 2, 3, 4, 5, 6, 7]     # List of Numbers
if (length := len(numbers)) > 5:
    print(f"List has {length} elements, which is more than 5")
else:
    print(f"List has {length} elements, which is less than 5")



# 4. Function greet(name) banao: name → str ,Return type → str ,Return "Hello, {name}"
# Problem 4

def greet(name: str) -> str:
    return f"Hello, {name}" 

# Testing
print(check := greet("Shanzail"))




'''5. Function calculate_total(price, quantity) banao:price → float ,quantity → int
Return type → float ,Total price return karo'''
# Problem 5

def calculate_total(price: float, quantity: int) -> float:
    total = price * quantity
    return total

# Testing 
print(result := calculate_total(150.7, 7))




'''6. Function find_largest(numbers) banao:
numbers → list[int]
Return type → int
List ka largest number return karo.'''
# Problem 6

def find_largest(numbers: list[int]) -> int:
    return max(numbers)

# Testing
print(result := find_largest([45, 65, 76, 43, 79]))



'''7. Match-case use karke number 1–5 ko programming concepts se map karo:
1 → Variables
2 → Loops
3 → Functions
4 → OOP
5 → File Handling
Invalid number → "Invalid Option"'''
# Problem 7

num = int(input("Enter Option Number: "))

match num:
    case 1: print("Variables")
    case 2: print("Loops")
    case 3: print("Functions")
    case 4: print("OOP")
    case 5: print("File Handling")
    case _: print("Invalid Option Oops,\nTry Again")



'''8. Match-case use karke grade system banao:
A → Excellent
B → Very Good
C → Good
D → Needs Improvement
F → Fail'''
# Problem 8 

grade = input("Enter a Grade: ").upper()

match grade:
    case "A": print("Excellent")
    case "B": print("Very Good")
    case "C": print("Good")
    case "D": print("Needs Improvement")
    case "F": print("Fail")
    case _: print("Invalid Grade\nWrite Again")




# 9. Match-case calculator banao jo:  + , - , * , / , % support kare. ZeroDivisionError bhi handle karo.
# Problem 9 

a = int(input("Enter First Num: "))
operator = input("Enter Operator: ")
b = int(input("Enter Second Num: "))

try:
    match operator:
        case "+": result = a + b
        case "-": result = a - b
        case "*": result = a * b
        case "/": result = a / b
        case "%": result = a % b
        case _: result = "Invalid Operator"
    
    print(f"{a} {operator} {b} is : {result}")

except ZeroDivisionError:
    print("Cannot Divide by ZERO ")




# 10. User se integer input lo. ValueError handle karo aur program crash na hone do.
# Problem 10

try:
    num = int(input("Enter an Integer: "))
    print(f"You Entered: {num}")
except ValueError:
    print("Inavlid Input! please enter an Integer")



# 11. List: numbers = [10, 20, 30, 40, 50] ,User se index lo aur element print karo. ,Handle: ValueError/IndexError
# Problem 11 

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter Index: "))
    print(numbers[index])

except ValueError:
    print("Invalid Input! Please Enter a Number")

except IndexError:
    print("Index out of Range")



'''12. student = {
    "name": "Shanzail",
    "age": 21,
    "city": "Hyderabad"
}
User se key lo aur value print karo.
Handle:
KeyError / ValueError agar koi numeric conversion use karai'''
# Problem 12

student = {
    "name": "Shanzail",
    "age": 21,
    "city": "Hyderabad"
}

try: 
    key = input("Enter Key to Search: ")
    print(student[key])

except KeyError:
    print("Key not found in Dictionary")

except ValueError:
    print("Invalid numeric conversion")



'''13. Function safe_int(value) banao jo string ko integer mein convert kare. Agar conversion fail ho:
Invalid Number return karo.'''
# Problem 13

def safe_int(value) -> str:
    try:
        result = int(value)
        return result
    except ValueError:
        return "Invalid Number"
    
# Testing
print(safe_int("123"))
print(safe_int(123))
print(safe_int("abc"))





'''14. Function check_age(age) banao. Rules: 
age < 0       → raise ValueError
age < 18      → "Underage"
age >= 18     → "Adult" 
Exception ko function ke bahar try/except se handle karo.''' 
# Problem 14 

def check_age(age: int):
    if age < 0:
        raise ValueError("Age Cannot be Negative")
    elif age < 18:
        return "UnderAge"
    else:
        return "Adult"
    
# Testing
try:
    result = check_age(5)
    print(result)
except ValueError as e:
    print(e)




'''15. Function check_marks(marks) banao.
Rules: marks < 0 or marks > 100 → raise ValueError , otherwise → "Valid Marks"'''
# Problem 15

def check_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError ("Marks must be between 0 to 100")
    else:
        return "Valid Marks"
    
# Testing 
try: 
    result = check_marks(97)
    print(result)
except ValueError as e:
    print(e)





'''16. Function withdraw(balance, amount) banao.
Rules:
amount <= 0 → raise ValueError
amount > balance → raise ValueError
otherwise → new balance return karo'''
# Problem 16 

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    elif amount > balance:
        raise ValueError("Insufficient Balance")
    else:
        new_balance = balance - amount
        return new_balance
    
# testing 
try:
    result = withdraw(5000, 2000)
    print(result)
except ValueError as e:
    print(e)




'''17. User se two numbers lo aur addition perform karo.
Structure MUST be:
try:
    ...
except:
    ...
else:
    ...
else mein successful result print karo.'''
# Problem 17 

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
    result = a + b

except ValueError:
    print("Invalid input! Please enter numbers")

else:
    print(f"Result: {result}")




'''18. Function convert_number(text) banao.
try mein string ko integer mein convert karo.
Error → except
Successful conversion → else
Converted number return karo.'''
# Problem 18 

def convert_number(text: str):
    try: 
        num = int(text)
    except ValueError:
        print("Invalid Input! Conversion failed")
    else:
        print("Conversion Successful!")
        return num
    
# Testing
result = convert_number("123")
print(result)
print(type(result)) # for type check 




'''19. data.txt ko read karne ka program banao. 
Use: try: ...
finally:
    print("File operation completed")
Agar file exist nahi karti to appropriate exception handle karo.'''
# Problem 19

try:
    with open("Day 21 01_data.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")
finally:
    print("File operation completed")




'''20. Division program banao jisme:
try → calculation
except → error
finally → "Calculation Finished"
Finally har situation mein execute hona chahiye.'''
# Problem 20 

try:
    a = int(input("Enter a first number: "))
    b = int(input("Enter a second number: "))
    result = a / b
    print(f"Result is {result}")

except ValueError:
    print("Invalid input! Please enter numbers")

except ZeroDivisionError:
    print("Cannot divide by zero!")

finally:
    print("Calculation finished")




'''21. Function main() banao jo:
user se name le , user se age le
formatted message print kare.
Program ko:
if __name__ == "__main__":
    main()
ke through run karo.'''
# Problem 21 

def main():
    name = input("Enter your Name: ")
    age = int(input("Enter your age: "))
    print(f"Hello {name},\nyou are {age} years old")

if __name__ == "__main__":
    main()




'''22. Global variable:
balance = 1000
Function deposit(amount) banao jo global keyword use karke balance increase kare.
Phir function ko 3 different amounts ke saath call karo.'''
# Problem 22

balance = 1000     # global variable
def deposit(amount: int):
    global balance
    balance = balance + amount

# testing 
deposit(500)
deposit(1000)
deposit(2000)
print(balance)




'''23. List: languages = ["Python", "Java", "C++", "JavaScript", "Go"]
enumerate() use karke print karo:
1. Python
2. Java
3. C++
Phir sirf Python aur JavaScript ka index print karo.'''
# Problem 23

languages = ["Python", "Java", "C++", "JavaScript", "Go"]
# Part-1 pori list print ki
for num, lang in enumerate(languages, start=1):
    print(f"{num}. {lang}")

# Part-2 Sirf Python aur JS index
for index, lang in enumerate(languages):
    if lang == "Python" or lang == "JavaScript":
        print(f"{lang} is at index {index}")





'''24. List: numbers = [1,2,3,4,5,6,7,8,9,10]
List comprehension use karke:
a) Even numbers ki list banao.
b) Odd numbers ki list banao.
c) Even numbers ke squares ki list banao.

Expected:
Even: [2, 4, 6, 8, 10]
Odd: [1, 3, 5, 7, 9]
Squares: [4, 16, 36, 64, 100]'''
# Problem 24

numbers = [1,2,3,4,5,6,7,8,9,10]

even = [num for num in numbers if num % 2 == 0]
odd = [num for num in numbers if num % 2 != 0]
square = [num ** 2 for num in numbers if num % 2 == 0]

print(f"Even Numbers List: {even}")
print(f"Odd Numbers List: {odd}")
print(f"Even Sqaure Numbers List: {square}")




'''⭐ 25. Final Challenge — Student Result Analyzer
Ek Student Result Analyzer banao jo tumhare OOP + Chapter 12 concepts ko combine kare.
Class:
Student

Attributes:
name
roll_no
marks

Methods:
total()
average()
grade()
result()
display()

Requirements:
1. Exception Handling
Roll number invalid ho → ValueError
Marks 0–100 se bahar ho → raise ValueError

2. Match-Case
Grade determine karne ke liye:
A+ → 90+
A  → 80+
B  → 70+
C  → 60+
D  → 50+
F  → below 50

3. Type Hints
Methods aur functions mein proper type hints use karo.

4. List Comprehension
Students ki list se passed students ki list create karo.

5. Enumerate
Students display karte waqt:
Student 1
Student 2
Student 3

6. Try-Else
Student successfully create hone par else mein:
Student Added Successfully!
7. Try-Finally
Program end hone par:
=================================
Program Finished Successfully!
=================================
8. __name__ == "__main__"
Complete program main() ke through run karo.

Menu:
========== STUDENT RESULT ANALYZER ==========
1. Add Student
2. Show Students
3. Show Passed Students
4. Show Top Student
5. Exit
=============================================='''
# Problem 25 

class student:
    def __init__(self, name: str, roll_num: int, marks: list):
        self.name = name
        self.roll_num = roll_num
        self.marks = marks

    def total(self) -> float:
        return sum(self.marks)
    
    def average(self) -> float:
        return self.total() / len(self.marks)
    
    def grade(self) -> str:
        avg = self.average()
        match avg:
            case avg if avg >= 90: return "A+"
            case avg if avg >= 80: return "A"
            case avg if avg >= 70: return "B"
            case avg if avg >= 60: return "C"
            case avg if avg >= 50: return "D"
            case _: return "F"

    def result(self) -> str:
        if self.average() >= 50:  # Passing criteria
            return "PASS"
        else:
            return "FAIL"
        
    def display(self):
        print(f"Name: {self.name} , Roll_Number: {self.roll_num}, Marks: {self.marks}")
        print(f"Total: {self.total()}, Average: {self.average()}, Grade: {self.grade()}, Result: {self.result()}")


students = [] # Gloabl List

def add_student():
    global students

    try:
        name = input("Enter Name: ")
        roll_num = int(input("Enter Roll_Number: "))
        if roll_num <= 0:
            raise ValueError ("Roll Number must be Positive")
        
        marks = []
        for i in range(1,6):
            mark = int(input(f"Enter Marks {i}: "))
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be Between 0 to 100")
            marks.append(mark)

        new_student = student(name, roll_num, marks)
        students.append(new_student)

    except ValueError as e:
        print(f"Error" , e)

    else:
        print("Student Added Successfully!")



def show_students():
    global students

    if len(students) == 0:
        print("No Students Added yet")

    else:
        for num, s in enumerate(students, start=1):
            print(f"Student {num}")
            s.display()


def show_passed_students():
    global students

    passed = [s for s in students if s.result() == "PASS"]  # List Comprehension

    if len(passed) == 0:
        print("No Student have passed yet")
    else:
        for num, s in enumerate(passed, start=1):
            print(f"Passed Student {num}")
            s.display()


def show_top_student():
    global students

    if len(students) == 0:
        print("No students to compare")

    else:
        averages = [s.average() for s in students] # List comprehension

        highest_avg = max(averages)

        for s in students:
            if s.average() == highest_avg:
                print("Top Student:")
                s.display()
                break



def menu():
    print("========== STUDENT RESULT ANALYZER ==========")
    print("1. Add Student\n2. Show Students\n3. Show Passed Students\n4. Show Top Student\n5. Exit")
    print("==============================================")


def main():
    try:
        while True:
            menu()
            choice = int(input("Enter Your Choice: "))

            match choice:
                case 1:
                    add_student()

                case 2:
                    show_students()

                case 3:
                    show_passed_students()

                case 4:
                    show_top_student()

                case 5:
                    print("Exiting")
                    break

                case _:
                    print("Inavlid Choice")

    except ValueError:
        print("Please enter a valid number")

    finally:
        print("=================================")
        print("Program Finished Successfully!")
        print("=================================")

if __name__ == "__main__":
    main()




# TimeTaken = 210Mint
# Day 21 Overall Rating: 10/9.6 🌟
# is level ki complexity 
# (naye advanced concepts + massive final challenge) ke hisaab se solid pace