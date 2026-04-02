from models import Student, Faculty, TempFaculty
from functools import reduce

students = [
    Student("Rahul", 1, "CSE", 60000),
    Student("Anil", 2, "ECE", 40000),
    Student("Sita", 3, "IT", 80000)
]

faculty = [
    Faculty("Dr Sharma", 101, 50000),
    Faculty("Dr Reddy", 102, 25000),
    TempFaculty("Kumar", 103, 30000, "6 months")
]


# 1. Print all details (OOP)
print("---- ALL DETAILS ----")
for s in students:
    print(s.get_details())

for f in faculty:
    print(f.get_details())


# 2. Sorting (key)
print("\n---- SORTED DATA ----")

students.sort(key=lambda x: x.fees)
faculty.sort(key=lambda x: x.salary)

print("Students sorted by fees:")
for s in students:
    print(s.get_details())

print("\nFaculty sorted by salary:")
for f in faculty:
    print(f.get_details())


# 3. map()
print("\n---- STUDENT NAMES ----")
names = list(map(lambda s: s.name, students))
print(names)


# 4. filter()
print("\n---- FILTERED DATA ----")

high_fee_students = list(filter(lambda s: s.fees > 50000, students))
high_salary_faculty = list(filter(lambda f: f.salary > 30000, faculty))

print("High Fee Students:")
for s in high_fee_students:
    print(s.get_details())

print("\nHigh Salary Faculty:")
for f in high_salary_faculty:
    print(f.get_details())


# 5. reduce()
print("\n---- TOTAL CALCULATIONS ----")

total_fees = reduce(lambda acc, s: acc + s.fees, students, 0)
total_salary = reduce(lambda acc, f: acc + f.salary, faculty, 0)

print("Total Fees Collected:", total_fees)
print("Total Salary Paid:", total_salary)


# 6. Higher Order Function
def process_users(users, func):
    return list(map(func, users))


print("\n---- USING HIGHER ORDER FUNCTION ----")
processed_names = process_users(students, lambda s: s.name.upper())
print(processed_names)