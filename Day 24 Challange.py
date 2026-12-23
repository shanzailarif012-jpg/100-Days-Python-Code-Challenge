                                #  100 Days Python Challange 
                        # Day Twenty Four (24) Python 10 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role


# Q1 User se rows lo aur ye pyramid pattern print karo (5 rows ke liye):
#     *
#    ***
#   *****
#  *******
# *********

rows = int(input("Enter Rows: "))

for r in range(1, rows + 1):
    for j in range(rows - r):
        print(" " , end="")
    for s in range(2 * r - 1):
        print("*", end="")
    print()


# Q2 User se ek string lo (kam az kam 6 characters). Print karo:
# Pehla aur aakhri character
# Pehle 3 characters
# Aakhri 3 characters
# Poori string ulti (reverse) slicing se

user_name = input("Enter user_name: ")
print(f"{user_name[0]},{user_name[-1]}")  # first and last character
print(f"{user_name[0: 3]} ") # first 3 characters
print(f"{user_name[-3:]} ") # last 3 characters
print(f"{user_name[::-1]} ") # reverse string




# Q3 User se ek sentence lo. Print karo:
# Sab uppercase aur sab lowercase
# Har word ka pehla letter capital (title case)
# Sentence mein kitne words hain (split() se)

user_s = input("Enter Sentense: ")
u_case = user_s.upper()
l_case = user_s.lower()
c_case = user_s.title()
s_case = user_s.split()
count_case = len(s_case)
print(u_case)
print(l_case)
print(c_case)
print(count_case)



# Q4 User se ek string lo aur batao uss mein kitne vowels hain aur kitne consonants. Output: Vowels: <n>, Consonants: <n>

user = input("Enter a city name: ")
vowels = 0
consonants = 0

for ch in user:
    if ch.isalpha():
        if ch in "aeiou":
            vowels +=1
        else:
            consonants +=1

print(f"Total Vowels in user is {vowels} and Total Cosonants in user is {consonants}")



# Q5 User se ek word lo aur check karo ke wo palindrome hai ya nahi. Output: <word> is a palindrome ya <word> is not a palindrome. Case ka farq ignore karo (Madam bhi palindrome hai).

user_word = input("Enter a word: ")
if user_word.lower() == user_word[::-1]:
    print(f"Word {user_word} is Palidrome")
else:
    print(f"Word {user_word} is not Palidrome")


# Q6 User se 5 numbers lo aur list mein store karo. Print karo:
# List ka sum
# Sab se bada aur sab se chhota number
# List ascending order mein sorted

user_list = []
f_no = int(input("Enter First Number: "))
user_list.append(f_no)
s_no = int(input("Enter Second Number: "))
user_list.append(s_no)
t_no = int(input("Enter Third Number: "))
user_list.append(t_no)
fourth_no = int(input("Enter Fourth Number: "))
user_list.append(fourth_no)
five_no = int(input("Enter Five Number: "))
user_list.append(five_no)

print(sum(user_list)) # Sum of List
print(max(user_list)) # Max of List
print(min(user_list)) # Min of List
ascending_order = sorted(user_list)
print(ascending_order)



# Q7 Ek list banao [12, 7, 25, 3, 18, 40, 9]. Us mein se sirf even numbers nikal kar nayi list mein daalo aur print karo. Phir original list mein se duplicates hata ke (agar koi ho) unique elements ki ginti print karo.

num = [12, 7, 25, 3, 18, 40, 9]
even_num = []

for n in num:
    if n % 2 == 0:
        even_num.append(n)

print(even_num)
updated_num = len(set(num))
print(updated_num)


# Q8 (Tuples): Ek tuple banao ("Ali", 21, "Karachi", 3.5). Print karo:
# Tuple ki length
# Index 1 se 3 tak slice
# Tuple ko unpack karke 4 alag variables mein daalo aur print karo: Name: Ali, Age: 21, City: Karachi, CGPA: 3.5

t_list = ("Ali", 21, "Karachi", 3.5)
print(len(t_list)) # length of tuple
print(t_list[1:4]) # Index slice 1 se 3 
name, age, city, CGPA = t_list
print(f"Name: {name}, Age: {age}, City: {city}, CGPA: {CGPA}")


# Q9 Ek dictionary banao jis mein 3 students ke naam (keys) aur unke marks (values) hon. Phir:
# User se ek naam lo aur uske marks print karo (agar naam na mile to Student not found)
# Sab students ke marks ka average print karo
# Sab se zyada marks wale student ka naam print karo

user = input("Enter Student Name: ")
students = {

    "Ali" : 76,
    "Ahmed" : 55,
    "Furqan" : 88
}

if user in students:
    print(students[user])
else:
    print("Student not found")

average = sum(students.values()) / len(students)
print(f"Average Marks: {average}")

max_student = max(students, key=students.get)
print(f"Topper Student: {max_student}")



# Q10 (Sets + Mix Challenge): Do sets banao:
# python
# python_students = {"Ali", "Sara", "Ahmed", "Zain"}
# flask_students = {"Sara", "Zain", "Hina", "Bilal"}

# Print karo:

# Dono courses mein kaun hai (intersection)
# Kam az kam ek course mein kaun hai (union)
# Sirf Python mein kaun hai (difference)
# Sirf ek course mein kaun hai (symmetric difference)

python_students = {"Ali", "Sara", "Ahmed", "Zain"}
flask_students = {"Sara", "Zain", "Hina", "Bilal"}

print(python_students & flask_students) # Dono me kaun hay 
print(python_students | flask_students) # Ek Courses me ye log hein
print(python_students.difference(flask_students)) # Sirf Python wale
print(python_students.symmetric_difference(flask_students)) # Sirf ek course wale students


# Day 24 Result: 8/10 👏