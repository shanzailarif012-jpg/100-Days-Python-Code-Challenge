                        #  100 Days Python Challange 
                        # Day Eighteen(18) Python 25 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role

'''#1 Create a class Animal.
Method:
speak()
Print:
Animal is speaking'''

#Problem 1 

class Animal:
    def speak(self):
        print("Animal is Speaking")

c1 = Animal()
c1.speak()


#2 Create a class Dog that inherits from Animal. Call speak() using a Dog object.

class Dog(Animal): # Inherit From Q1 Class Animal
    pass
    
c2 = Dog()
c2.speak()


#3 Create a class Cat that inherits from Animal. Add method meow()

class Cat(Animal):
    def meow(self):
        print("Meow Meow")

c3 = Cat()
c3.meow()


#4 Create a class Bird that inherits from Animal. Method fly()

class Bird(Animal):
    def fly(self):
        print("Birds are Flying")

c4 = Bird()
c4.fly()

'''#5 Create a class Employee.
Attributes
name
salary

Create class
Manager(Employee)
Method
display()
Print all information.
🔹 Using super()'''

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary):
        super().__init__(name, salary)   # Employee ka __init__ call kiya

    def display(self):
        print(self.name, self.salary)

c5 = Manager("Ali Ahmed", 70000)
c5.display()


'''#6 Create Person
Constructor
name
age'''

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

c6 = Person("Waleed",25)


'''#7 Create
Student(Person)
Use
super().__init__()
Add
roll_no'''

class Student(Person):
    def __init__(self, name, age,rollno):
        super().__init__(name, age)
        self.rollno = rollno

c7 = Student("Junaid",23,37)
print(c7.name,c7.age,c7.rollno)


'''#8 Create
Teacher(Person)
Add
subject
Use super().'''

class Teacher(Person):
    def __init__(self, name, age,subject):
        super().__init__(name, age)
        self.subject = subject

    def display(self):
        print(f"Name {self.name} , Age is {self.age} , Subject is {self.subject}")

c8 = Teacher("Ayesha Ameen",30,"English Teacher")
c8.display()


'''#9 Create
Vehicle
Constructor
brand
Create
Car(Vehicle)
Constructor
model
Use super().'''

class Vehicle:
    def __init__(self,brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand,model):
        super().__init__(brand)
        self.model = model

    def display(self):
        print(f"Brand {self.brand} , Model is {self.model}")

c09 = Car("Suzuki",2026)
c9 = Car ("Toyota",2026)

c09.display()
c9.display()


'''#10 Create
Shape
Attribute
color
Create
Rectangle(Shape)
Attributes
length
width
Use super().'''

class Shape:
    def __init__(self,color):
        self.color = color

class Rectangle(Shape):
    def __init__(self, color,length,width):
        super().__init__(color)
        self.length = length
        self.width = width

    def display(self):
        print(f"Length of Rectangle is {self.length} , Width is {self.width}, Color is {self.color}")

c10 = Rectangle("White",76,90)
c10.display()


'''#11 Create
Animal
Method
sound()
prints
Some sound'''

class Animal:
    @staticmethod
    def sound():
        print("Some Sound")

# Implementation
Animal.sound()


'''#12 Override
sound()
inside Dog.
Output
Bark'''

class Dog(Animal):
    def sound(self):
        print("Bark Bark")

c12 = Dog()
c12.sound()


'''#13 Override
inside Cat.
Output
Meow'''

class Cat(Animal):
    def sound(self):
        print("Meow")

c13 = Cat()
c13.sound()


'''#14 Override
inside Cow.
Output
Moo'''

class Cow(Animal):
    def sound(self):
        print("Moo")

c14 = Cow()
c14.sound()


#15 Call overridden methods using different objects.

class Animal:
    def sound(self):
        print("Some Sound")

class Dog(Animal):
    def sound(self):
        print("Bark Bark")

class Cat(Animal):
    def sound(self):
        print("Meow")

# Implemenation Testing

c15 = [Animal(),Dog(),Cat()]
for a in c15:  # Loop in List C15
    a.sound()


'''#16 Create BankAccount
Attributes
name
balance
Method
show_balance()
Create
SavingAccount
Add
interest_rate'''

class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")

class SavingAccount(BankAccount):
    def __init__(self, name, balance,interest_rate):
        super().__init__(name, balance)
        self.interest_rate = interest_rate

# implementation
c16 = SavingAccount("Yasir Khan",89000,20)
c16.show_balance()


'''#17 Create
Book
Attributes
title
author
Create
LibraryBook
Add
shelf_no'''

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

class LibraryBook(Book):
    def __init__(self, title, author,shelf_no):
        super().__init__(title, author)
        self.shelf_no = shelf_no

    def display(self):
        print(f"BookTitle: {self.title}\nBookAuthor: {self.author}\nIn ShelfNo: {self.shelf_no}")
# Test Implement
c17 = LibraryBook("PythonCourse","CodeWithHarry",26)
c17.display()


'''#18 Create
Mobile
Attributes
company
price
Create
SmartPhone
Add
ram
storage'''

class Mobile:
    def __init__(self,company,price):
        self.company= company
        self.price = price

class SmartPhone(Mobile):
    def __init__(self, company, price,ram,storage):
        super().__init__(company, price)
        self.ram = ram
        self.storage = storage

    def display(self):
        print(f"Company: {self.company}\nRam: {self.ram}\nStorage: {self.storage}\nPrice: {self.price}")

c18 = SmartPhone("Apple 11 ProMax",245000,16,512)
c18.display()


'''#19 Create Employee
Method
work()
Create
Programmer(Employee)
Override
work()'''

class Employee:
    def work(self):
        print("Software Developer")

class Programmer(Employee):
    def work(self):
        print("Web Developer")

c19 = Programmer()
c19.work()


'''#20 Create Student
Method
study()
Create
Topper(Student)
Override
study()'''

class Student:
    def study(self):
        print("Iam Studying In 3rd Year")

class Topper(Student):
    def study(self):
        print("Currently in 3rd Year 6th Semester")

c20 = Topper()
c20.study()


'''#21 Create Person
↓
Employee
↓
Manager
(Multi-Level Inheritance)
Print all information.'''

class Person:
    def __init__(self,name):
        self.name = name

class Employee(Person):
    def __init__(self, name,employee_id):
        super().__init__(name)
        self.employee_id = employee_id

class Manager(Employee):
    def __init__(self, name, employee_id,department):
        super().__init__(name, employee_id)
        self.department = department

    def display(self):
        print(f"Person Name: {self.name}\nEmployee_ID: {self.employee_id}\nDepartment:{self.department}")

c21 = Manager("Iqbal ALi","SE-01","Software Engineer")
c21.display()


'''#22 Create Vehicle
↓
Car
↓
SportsCar
Use constructors of all classes.'''

class Vehicle:
    def __init__(self,brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand,car_name):
        super().__init__(brand)
        self.car_name = car_name

class SportsCar(Car):
    def __init__(self, brand, car_name,specifications):
        super().__init__(brand, car_name)
        self.specification = specifications

    def display(self):
        print(f"CarBrand: {self.brand}\nCarName: {self.car_name}\nSpecifications: {self.specification}")

c22 = SportsCar("Honda","Civic","RS Turbo")
c22.display()


'''#23 Create Animal
↓
Dog
↓
Puppy
Each class should have one unique method.'''

class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Bow Bow")

class Puppy(Dog):
    def play(self):
        print("Puppy is playing")

c23 = Puppy()
c23.eat()
c23.bark()
c23.play()


'''#24Create SchoolMember
↓
Teacher
↓
Principal
Display all data using inheritance.'''

class SchoolMember:
    def __init__(self,name):
        self.name = name

class Teacher(SchoolMember):
    def __init__(self, name,subject):
        super().__init__(name)
        self.subject = subject

class Principal(Teacher):
    def __init__(self, name, subject,experience):
        super().__init__(name, subject)
        self.experience = experience

    def display(self):
        print(f"Name: {self.name}\nSubjectTeacher: {self.subject}\nExperience: {self.experience}")

c24= Principal("Rida Tanveer","Mathamatics","5Years")
c24.display()



'''#25 ⭐ 25. Final Challenge – School Management System
Create the following inheritance hierarchy:
Person
        │
        ▼
Student
        │
        ▼
Monitor

Person
Attributes:
name
age

Student
Additional Attributes:
roll_no
marks (5 subjects)
Methods:
calculate_total()
calculate_average()
highest_marks()
lowest_marks()
result()

Monitor
Additional Attribute:
duty
Methods:
display_report()
Output format:
========== SCHOOL REPORT ==========
Name:
Age:
Roll No:
Marks:
Total:
Average:
Highest:
Lowest:
Result:
Duty:
=================================='''

# Problem 25

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age,roll_no,marks):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.marks = marks
 
    def calculate_total(self):
        total = sum(self.marks)
        return total

    def calculate_average(self):
        average = (self.calculate_total())/5
        return average
    
    def highest_marks(self):
        highest = max(self.marks)
        return highest
    
    def lowest_marks(self):
        lowest = min(self.marks)
        return lowest
    
    def result(self):
        if self.calculate_average()>=40:
            result = "PASS"
        else:
            result = "FAIL"
        return result

class Moniter(Student):
    def __init__(self, name, age, roll_no, marks,duty):
        super().__init__(name, age, roll_no, marks)
        self.duty = duty

    def display(self):
        print("========== SCHOOL REPORT ==========")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Roll No: {self.roll_no}")
        print(f"Marks: {self.marks}")
        print(f"Total: {self.calculate_total()}")
        print(f"Average: {self.calculate_average()}")
        print(f"Highest: {self.highest_marks()}")
        print(f"Lowest: {self.lowest_marks()}")
        print(f"Result: {self.result()}")
        print(f"Duty: {self.duty}")
        print("==================================\n\n ")


# Testing Implementation

c25 = Moniter("Ali", 21, 1, [80, 90, 70, 60, 85], "Student")
c25.display()

s1 = Moniter("Yahya",22,2,[67, 87, 54, 87, 67],"Student")
s1.display()


# TimeTaken = 110Mint
# Day 18 🏆 Final Rating: 9.9/10

# Overall Comment
# Sach kahun to Day 1 aur Day 18 ke code me zameen aasman ka farq hai. 
# Shuru me tum simple functions likh rahe the, aur ab multiple classes, 
# inheritance, overriding aur super() confidently use kar rahe ho. 
# Ye improvement clearly dikh rahi hai.

# Ek aur cheez jo mujhe sabse achi lagti hai: tum AI se direct solution lene ke bajaye
#  pehle khud solve karte ho, phir review ke liye bhejte ho. Isi wajah se 
# tumhari problem-solving speed aur confidence dono improve ho rahe hain.




    
    


        












