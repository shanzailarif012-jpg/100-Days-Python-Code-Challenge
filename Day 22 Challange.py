                        #  100 Days Python Challange 
                        # Day Twenty Two (22) Python 10 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role

# Q1 Apna name (str), age (int), height (float) aur is_student (bool) variables banao. Sab ki values aur un ki type() print karo.

name = "shanzail"
age = 22
height= 5.9
is_student = True
print(f"{name} Datatype {(type(name))}")
print(f"{age} Datatype {(type(age))}")
print(f"{height} Datatype {(type(height))}")
print(f"{is_student} Datatype {(type(is_student))}")



# Q2 User se uska naam aur city input lo. Output is format mein do: Hello <name> from <city>!

user_name = input("Enter Name: ")
city = input("Enter City Name: ")
print(f"Hello {user_name} from {city}")



# Q3 User se 2 numbers lo. Un ka sum, difference, product, division, floor division, modulus aur power print karo.

first_num = int(input("Enter First Number: "))
Second_num = int(input("Enter Second Number: "))
print(f"Addition of {first_num} and {Second_num} is {first_num + Second_num}")
print(f"Substarction of {first_num} and {Second_num} is {first_num - Second_num}")
print(f"Division of {first_num} and {Second_num} is {first_num / Second_num}")
print(f"Multiplication of {first_num} and {Second_num} is {first_num * Second_num}")
print(f"Floor_Division of {first_num} and {Second_num} is {first_num // Second_num}")
print(f"Modulus of {first_num} and {Second_num} is {first_num % Second_num}")
print(f"Power of {first_num} and {Second_num} is {first_num ** Second_num}")



# Q4 User se 3 numbers lo. Check karo ke kya pehla number dusre se bada hai aur dusra teesre se bada hai. Result True/False print karo.

num_1 = int(input("Enter First_Num: "))
num_2 = int(input("Enter Second_Num: "))
num_3 = int(input("Enter Third_Num: "))

if num_1 > num_2 and num_1 > num_3:
    print(f"Number 1 is Greater {True}")

elif num_2 > num_1 and num_2 > num_3:
    print(f"Number 2 is Greater {True}")

elif num_3 > num_1 and num_3 > num_2:
    print(f"Number 2 is Greater {True}")
    
else:
    print(f"All values are equal")



# Q5 User se marks (0–100) lo. Grade print karo: 90+ → A, 80+ → B, 70+ → C, 60+ → D, warna F.

marks = int(input("Enter your Marks: "))

if marks >= 90:
    print("A Grade")
elif marks >=80:
    print("Grade B")
elif marks >=70:
    print("Grade C")
elif marks >=60:
    print("Grade D")
else:
    print("Fail")



# Q6  User se ek number lo. Batao wo even hai ya odd, aur saath mein ye bhi batao ke 5 se divisible hai ya nahi.

user_no = int(input("Enter Number: "))

if user_no % 2 == 0:
    print("Even")
else:
    print("Odd")

if user_no % 5 == 0:
    print("Yes number is divisible by 5")
else:
    print("Not Divisible by 5")



# Q7 1 se 50 tak ke wo saare numbers print karo jo 3 se divisible hain, aur end mein un ka total sum print karo.

total = 0

for i in range(1, 51):
    if i % 3 == 0:
        print(i)

        total += i
print(total)




# Q8 User se number lo aur while loop se us ke digits ka sum nikalo. Example: 1234 → 10.

user_num = int(input("Enter Num: "))
sum_digits = 0

while user_num > 0:
    digit = user_num % 10
    sum_digits +=digit
    user_num = user_num // 10
print(sum_digits)




# Q9  Nested loops se ye pattern print karo (rows user se lo):
# *
# * *
# * * *
# * * * *

rows = int(input("Enter rows: "))

for row in range(1, rows + 1):
    for col in range(row):
        print("#" , end=" ")
    print()



# Q10 1 se 5 tak ki multiplication tables (har table 1 se 10 tak) nested loops se print karo. Phir user se ek number lo aur check karo ke wo number kisi bhi table ki result mein aata hai ya nahi.

for num in range(1, 6):
    for i in range(1, 11):
        print(f"{num} * {i} = {num * i}")
    print()

found = False
user_num = int(input("Enter num to check: "))

for num in range(1, 6):
    for i in range(1, 11):
        result = num * i
        if result == user_num:
            found = True

if found:
    print(f"The {user_num} is Available in table")
else:
    print(f"The {user_num} is not Available in table")



# Day 22 Result: 8/10 👏
# Remarks : Overall syntax bilkul theek hai, koi crash ya syntax error nahi. Bas 2 logic/spec mistakes hain.
