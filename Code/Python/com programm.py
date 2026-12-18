"""
num = int(input("Enter a number: "))
i = 1
factorial = 1
while i <= num:
    factorial *= i
    i += 1
print("Factorial of", num, "is", factorial)
"""
"""
class Student:
    student_id : str
    name : str
    gap : float
    
students = [
    Student("6830202086", "Titirat Prabpinart", 3.75),
    Student("6830202087", "Nattapong Srichan", 3.00),
    Student("6830202388", "Raksina Prempredakul", 3.50)
]

for s in students:
    print(s.student_id, s.name, s.gap)
"""
"""
text = input("Enter a string: ")
reverse = ""

for letter in reversed(text):
    reverse = reverse + letter

print(reverse)
"""
"""
text = ""
for letter in "ABCDEF":
    text = text + letter
    print(text)
"""
text = input("Enter text: ")

reverse_text = text[::-1]

if text.lower() == reverse_text.lower():
    print(text, "-->", text, "yes")
else:
    print(text, "-->", reverse_text, "No")