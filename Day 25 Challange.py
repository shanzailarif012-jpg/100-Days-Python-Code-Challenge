                                #  100 Days Python Challange 
                        # Day Twenty Five (25) Python 5 Questions 
print("\t\t\t\t\tDev.Shanzail Backend Developer") # Name And Role

# Q1 (Pattern Printing): User se rows lo aur ye number pattern print karo (5 rows ke liye):
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

'''rows = int(input("Enter Rows Number: "))
for r in range(1, rows+ 1):
    for j in range(1, r + 1):
        print(j , end=" ")
    print()'''



# Q2 (Pattern Printing): User se rows lo aur ye ulta pyramid print karo (5 rows ke liye):
# *********
#  *******
#   *****
#    ***
#     *

'''user_rows = int(input("Enter Rows: "))

for r in range(user_rows, 0, -1):
    for j in range(user_rows - r):
        print(" ", end="")

    for k in range(2 * r - 1):
        print("*", end="")

    print()'''



# Q3 (String Indexing & Slicing): User se ek string lo. Print karo:
# Sirf even index wale characters ([::2])
# Sirf odd index wale characters
# Beech ka character (agar length odd ho), warna beech ke 2 characters


'''user_name = input("Enter your FullName: ")

evenindex = user_name[::2]
oddindex = user_name[1::2]

print(f"Even Characters in FullName: {evenindex}")
print(f"Odd Characters in FullName: {oddindex}")

mid_index = len(user_name) // 2

if len(user_name) % 2 == 1:
    print(user_name[mid_index])
else:
    print(user_name[mid_index -1 : mid_index + 1])'''



# Q4 (String Methods): User se ek sentence lo. Print karo:
# Sentence se extra spaces hata ke (strip())
# Har a ko @ se replace karke
# Check karo ke sentence "Python" se shuru hota hai ya nahi: True/False
# Kisi bhi ek letter (user se lo) ki sentence mein ginti (case ignore karo)

'''sentense = input("Enter Sentense: ")

cleaned = sentense.strip() 
replaced = cleaned.replace("a" , "@")
starts_python = cleaned.startswith("Python")
print(cleaned)
print(replaced)
print(starts_python)
letter = input("Enter Letter to Count: ")
count = cleaned.lower().count(letter.lower())
print(count)'''


# Q5 (String Manipulation): User se ek sentence lo aur us ke words ka order ulta karke print karo. Example: I love Python → Python love I.

sentence = input("Enter Sentense: ")

words = sentence.split()

reversed_words = reversed(words)
reverse_sentense = " ".join(reversed_words)
print(reverse_sentense)


# Day25 overall average 8.6 / 10

# Problem Solving & Logic: 9 / 10
# Python Methods & Slicing: 9 / 10
# Loops & Boundaries (Q1): 6.5 / 10
# Code Cleanliness: 8.5 / 10