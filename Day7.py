
# ==========================================
# DAY 7 - PYTHON COMPLETE REVISION
# Java Streams API, Collectors, Optional,
# Date and Time
# ==========================================


# 1. LIST COMPREHENSION
# Filter data and create a new list

students = [
    {"name": "priyanshi", "marks": 90},
    {"name": "tony", "marks": 80},
    {"name": "john", "marks": 70},
    {"name": "steve", "marks": 60},
    {"name": "steave", "marks": 50}
]

result = [
    s["name"]
    for s in students
    if s["marks"] >= 60
]

print("Passed students:", result)

# s = one dictionary
# s["name"] = returns only name
# s["marks"] = returns only marks


# 2. MAP()
# Transform each element

marks = [30, 50, 80, 25, 40, 90]

result = list(map(lambda x: x + 5, marks))

print("Updated marks:", result)

# Convert names into uppercase

names = ["asha", "rahul", "meera", "dev"]

result = list(map(str.upper, names))

print("Uppercase names:", result)


# 3. FILTER()
# Select elements based on condition

marks = [82, 45, 91, 32, 34, 2, 56]

passed = list(filter(lambda m: m >= 40, marks))

print("Passed marks:", passed)

# Alternative using List Comprehension

passed = [m for m in marks if m >= 40]

print("Passed:", passed)


# 4. SORTED()
# Ascending order

marks = [82, 45, 91, 32, 34, 2, 56]

result = sorted(marks)

print("Ascending:", result)

# Descending order

result = sorted(marks, reverse=True)

print("Descending:", result)

# Sort dictionaries based on marks

students = [
    {"name": "Asha", "marks": 82},
    {"name": "Rahul", "marks": 45},
    {"name": "Meera", "marks": 91}
]

result = sorted(
    students,
    key=lambda s: s["marks"],
    reverse=True
)

print("Sorted students:", result)


# 5. COUNT, SUM, MIN, MAX, AVERAGE

marks = [82, 45, 91, 32, 34, 2, 56]

print("Count:", len(marks))
print("Sum:", sum(marks))
print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Average:", sum(marks) / len(marks))

# Count passed students

passed = list(filter(lambda m: m >= 40, marks))

print("Passed count:", len(passed))


# 6. ANY() AND ALL()

marks = [82, 45, 91, 38, 67]

# Any: At least one condition must be True

result = any(m < 40 for m in marks)

print("Any student failed:", result)

# All: Every condition must be True

result = all(m >= 40 for m in marks)

print("All students passed:", result)


# 7. REDUCE()
# Convert multiple values into one result

from functools import reduce

nums = [1, 2, 3, 4, 5, 6]

# Sum using reduce

result = reduce(lambda a, b: a + b, nums)

print("Total:", result)

# Multiplication using reduce

result = reduce(lambda a, b: a * b, nums)

print("Product:", result)


# 8. DICTIONARY - GET() AND ITEMS()

student = {
    "name": "Priyanshu",
    "marks": 90
}

# Access value safely

print(student.get("name"))
print(student.get("age", 0))

# Access both keys and values

for key, value in student.items():
    print(key, value)


# 9. DICTIONARY COMPREHENSION

numbers = [1, 2, 3, 4, 5]

result = {x: x * x for x in numbers}

print("Squares:", result)


# 10. GROUPING BY
# Group students according to grade

from collections import defaultdict

students = [
    {"name": "Asha", "grade": "A"},
    {"name": "Rahul", "grade": "B"},
    {"name": "Meera", "grade": "A"}
]

groups = defaultdict(list)

for s in students:
    groups[s["grade"]].append(s["name"])

print("Groups:", dict(groups))


# 11. JOINING()
# Combine multiple strings into one string

names = ["Asha", "Rahul", "Meera", "Dev"]

result = ", ".join(names)

print("Joined names:", result)


# 12. OPTIONAL - NONE HANDLING

name = None

if name is not None:
    print(name)
else:
    print("Name not available")

# Safe dictionary access

student = {"name": "Tony"}

marks = student.get("marks", 0)

print("Marks:", marks)


# 13. DATE AND TIME

from datetime import date, datetime, timedelta

# Current date

today = date.today()

print("Today:", today)

# Specific date

my_date = date(2026, 12, 26)

print("My date:", my_date)

# Current date and time

now = datetime.now()

print("Current time:", now)

# Future date after 30 days

future_date = today + timedelta(days=30)

print("Future date:", future_date)

# Past date

past_date = today - timedelta(days=10)

print("Past date:", past_date)

# Difference between two dates

start = date(2026, 12, 16)
end = date(2027, 2, 22)

difference = end - start

print("Difference in days:", difference.days)


# 14. DATE FORMATTING

today = datetime.now()

print(today.strftime("%d-%m-%Y"))
print(today.strftime("%H:%M:%S"))
print(today.strftime("%B"))


# 15. COUNTER()
# Count frequency of elements

from collections import Counter

names = ["A", "B", "A", "C", "B", "A"]

result = Counter(names)

print("Frequency:", result)


# ==========================================
# JAVA STREAMS VS PYTHON QUICK REVISION
# ==========================================

# Java filter()       -> Python filter()
# Java map()          -> Python map()
# Java sorted()       -> Python sorted()
# Java collect()      -> Python list(), set(), dict()
# Java count()        -> Python len()
# Java reduce()       -> Python reduce()
# Java groupingBy()   -> Python defaultdict
# Java joining()      -> Python str.join()
# Java Optional       -> Python None handling
# Java LocalDate      -> Python date
# Java Period         -> Python date difference
