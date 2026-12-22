                        #  100 Days Python Challange 
                        # Day Twenty Three (23) Python 10 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role

# Q1 3 variables banao: item (str), price (float), quantity (int). Phir total = price * quantity nikalo aur print karo: Total bill for <item>: Rs. <total>. Saath mein type(total) bhi print karo.

item = "Hp Laptop"
price = 44500.50
quantity = 10
total = price * quantity 
print(f"Total Bill for {item}: Rs. {total}, Datetype of total is {type(total)}")



# Q2 User se uska naam, umar aur favorite language input lo. Output is format mein do: <name> is <age> years old and loves <language>. Umar ko int mein convert karna zaroori hai.

name = input("Enter your Name: ")
age = int(input("Enter your age: "))
favorite_language = input("Enter your Favorite_Language: ")
print(f"{name} is {age} years old and loves {favorite_language}")



# Q3  User se temperature Celsius mein lo. Use Fahrenheit mein convert karo (F = C * 9/5 + 32). Result 2 decimal places tak print karo.

temperature = float(input("Enter Temperature in Celsius: "))
F = temperature * 9 / 5 + 32
print(f"Temeprature Celsius {temperature} in Fehrenheit is {F:.2f}")



# Q4 User se ek saal (year) lo. Check karo ke wo leap year hai ya nahi. Rules: 4 se divisible ho aur 100 se na ho, ya phir 400 se divisible ho. Sirf True ya False print karo.

year = int(input("Enter year: "))
def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0

print(is_leap_year(year))



# Q5 User se 3 sides lo. Triangle ki type batao: Equilateral (teeno barabar), Isosceles (2 barabar), Scalene (koi barabar nahi).

side_1 = int(input("Enter Tringle side_1: "))
side_2 = int(input("Enter Tringle side_2: "))
side_3 = int(input("Enter Tringle side_3: "))

if side_1 == side_2 and side_2 == side_3:
    print("Equilateral Triangle")
elif side_1 == side_2 or side_1 == side_3  or side_2 == side_3:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")



# Q6  User se ek number lo. Batao wo positive, negative ya zero hai. Saath mein ye bhi batao ke wo 3 aur 7 dono se divisible hai ya nahi.

user_no = int(input("Enter Number: "))

if user_no > 0:
    print("Positive Number")
elif user_no <0:
    print("Negative Number")
elif user_no == 0:
    print("Number is Zero ")
else:
    print("Please Enter Only Numbers Digits")

if user_no % 3 == 0:
    print("Number is Divisible by 3")
elif user_no % 7 == 0:
    print("Number is Divisible by 7")
else:
    print(f"{user_no} is Not Divisilble by Both 3 and 7")



# Q7 1 se 30 tak ke numbers print karo, lekin:
# 3 ka multiple ho to number ki jagah Fizz
# 5 ka multiple ho to Buzz
# dono ka multiple ho to FizzBuzz

for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)




# Q8 User se ek number lo aur while loop se us ko reverse karo. Example: 1234 → 4321. Last mein reversed number print karo.

user_num = int(input("Enter Num: "))
reverse_no = 0 

while user_num > 0:
    digit = user_num % 10
    reverse_no = reverse_no * 10 + digit
    user_num = user_num // 10
print(reverse_no)



# Q9 (Nested Loop): Nested loops se ye pattern print karo (rows user se lo). Character * hi use karna:
# * * * * *
# * * * *
# * * *
# * *
# *
# (Ye ulta triangle hai, 5 rows ke liye.)

rows = int(input("enter rows: "))

for i in range(1, rows + 1):
    for j in range(rows - i  +1):
        print("*" , end=" ")
    print()


# Q10 (Mix Challenge): Nested loops se 2 se 30 tak ke saare prime numbers print karo (ek line mein, space ke saath). End mein total prime numbers ki ginti bhi print karo: Total primes: <count>.

count = 0

for num in range(2, 31):
    is_prime = True
    for d in range(2, int (num ** 0.5) + 1):
        if num % d == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
        count += 1
print(f"Total prime Num: {count}")

# Day 23 Result: 8.5/10 👏