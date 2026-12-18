students = [[201, "Arun Kumar", "11", 87],
[202, "Meenakshi R", "12", 82],
[203, "Rajeshwari Nair", "12", 100],
[204, "Suresh Babu", "11", 76],
[205, "Anitha Subramaniam", "11",99]]

"""
for student in students:
    if student[2] == "12":
        print(student)
"""
"""
for student in students:
    if student[2] == "11":
        print(student[1])
"""
"""
for student in students:
    if student[2] == "11" and student[3] >= 90:
        print(student[0], student[1])
"""
"""
highest = 0
for student in students:
    if student[2] == "11" and student[3] > highest:
        highest = student[3]
print(student[1], highest)
"""
"""
total = 0
count = 0
for student in students:
    if student[2] == "12":
        total += student[3]
        count += 1
print(total / count)
"""
"""
count = 0
for student in students:
    if student[2] == "12" and student[3] > 90:
        count += 1
print(count)
"""
centum = []
for student in students:
    if student[3] == 100:
        centum.append([student[0], student[1]])
print(centum)
