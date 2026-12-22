marks={
    "Asha":83,
    "Priyanshi":90,
    "Siyaram":43,

}

marks["Asha"]=79

print(marks["Siyaram"])
print(len(marks))
print(marks)

print(marks.get("asha"));

print(marks.get("Priyanshi",0))

print("asha" in marks)

marks.pop("Siyaram")

print(marks.keys())

print(marks.values())

print(marks.items());

# Q2

marks1={
    "Asha":83,
    "priyanshiu":90,
    "Siyaram":40
}

for name,score in marks1.items():
    print(name,"->",score)

# Q3
marks3={
    "Asha":83,
    "priyanshiu":90,
    "Siyaram":40
}
for name in sorted(marks3):
    print(name,marks3[name])

name = "priyanshu"
count={};

for char in name:
    count[char]=count.get(char,0)+1

print(count)


# Q1
# Q1: Store 6 students' roll numbers and names using Dictionary

# Creating a dictionary
# Roll number is the key and student name is the value

students = {
    101: "Rahul",
    102: "Priyanshu",
    103: "Aman",
    104: "Rohit",
    105: "Ankit",
    106: "Neha"
}

# Printing the complete dictionary
print("Student Records:")
print(students)

# Q2: Print every key-value pair using items()

students = {
    101: "Rahul",
    102: "Priyanshu",
    103: "Aman",
    104: "Rohit",
    105: "Ankit",
    106: "Neha"
}

# items() returns both key and value
# key stores roll number and value stores student name

print("Roll Number and Student Name:")

for key, value in students.items():
    print(key, value)


# Q3: Sort dictionary by roll number
# Java equivalent: TreeMap

# Creating dictionary in unsorted order
students = {
    104: "Rohit",
    101: "Rahul",
    106: "Neha",
    102: "Priyanshu",
    105: "Ankit",
    103: "Aman"
}

# Printing original dictionary
print("Original Dictionary:")
print(students)

# sorted() sorts dictionary items by keys
# dict() converts sorted key-value pairs back into dictionary

sorted_students = dict(sorted(students.items()))

# Printing sorted dictionary
print("Sorted Dictionary:")
print(sorted_students)

# Q4: Count frequency of each character in your name
# Java equivalent: getOrDefault()

# Taking name
name = "Priyanshu"

# Creating empty dictionary for character count
count = {}

# Traversing each character of name
for ch in name:

    # get(ch, 0):
    # If character exists, return its current count
    # If character does not exist, return 0
    # +1 increases the character count

    count[ch] = count.get(ch, 0) + 1

# Printing character frequency
print("Character Frequency:")

for key, value in count.items():
    print(key, value)



# Q5: Create Student class and sort students by marks
# Java equivalent: Comparable

# Creating Student class
class Student:

    # Constructor to initialize student details
    def __init__(self, rollNo, name, marks):
        self.rollNo = rollNo
        self.name = name
        self.marks = marks

    # __str__ returns student details as a string
    def __str__(self):
        return f"{self.rollNo} {self.name} {self.marks}"


# Creating 6 Student objects
students = [
    Student(101, "Rahul", 85),
    Student(102, "Priyanshu", 95),
    Student(103, "Aman", 75),
    Student(104, "Rohit", 85),
    Student(105, "Ankit", 90),
    Student(106, "Neha", 95)
]

# Sorting students by marks
# key=lambda s: s.marks selects marks for sorting
# reverse=True means highest marks first

students.sort(key=lambda s: s.marks, reverse=True)

# Printing sorted student records
print("Students Sorted by Marks:")

for s in students:
    print(s)


    # Q6: Sort 6 students using Python sort()
# Java equivalent: Collections.sort()

class Student:

    # Initializing student details
    def __init__(self, rollNo, name, marks):
        self.rollNo = rollNo
        self.name = name
        self.marks = marks

    # Converting object into readable string
    def __str__(self):
        return f"{self.rollNo} {self.name} {self.marks}"


# Creating list of 6 students
students = [
    Student(101, "Rahul", 85),
    Student(102, "Priyanshu", 95),
    Student(103, "Aman", 75),
    Student(104, "Rohit", 85),
    Student(105, "Ankit", 90),
    Student(106, "Neha", 95)
]

# Sorting list by marks in descending order
students.sort(key=lambda s: s.marks, reverse=True)

# Displaying sorted students
print("Sorted Students:")

for s in students:
    print(s)



    # Q7: Sort students by name and then by marks
# Java equivalent: Comparator

class Student:

    # Constructor to initialize student details
    def __init__(self, rollNo, name, marks):
        self.rollNo = rollNo
        self.name = name
        self.marks = marks

    # Returning student details
    def __str__(self):
        return f"{self.rollNo} {self.name} {self.marks}"


# Creating 6 students
students = [
    Student(101, "Rahul", 85),
    Student(102, "Priyanshu", 95),
    Student(103, "Aman", 75),
    Student(104, "Rahul", 95),
    Student(105, "Ankit", 90),
    Student(106, "Neha", 95)
]

# Sorting conditions:
# First: Name in ascending order
# Second: Marks in descending order
# -s.marks makes higher marks come first

students.sort(key=lambda s: (s.name, -s.marks))

# Printing final sorted records
print("Students Sorted by Name and Marks:")

for s in students:
    print(s)







# Session 2 – Complete Python Practical

names:list[str]=[]
names.append("Priyanshu");
names.append("Nitesh");
names.append("Aman");
names.append("Ram");

print(names);
print(names[0]);


# =====================================
# PYTHON FILE HANDLING - BASIC OPERATIONS
# =====================================

# 1. CREATE AND WRITE FILE
with open("story.txt", "w") as file:
    file.write("Python is easy.\n")
    file.write("I am learning Python.\n")
    file.write("File handling is useful.\n")

print("1. File created and data written successfully")


# 2. READ COMPLETE FILE
with open("story.txt", "r") as file:
    data = file.read()

print("\n2. Read Complete File:")
print(data)


# 3. READ ONE LINE
with open("story.txt", "r") as file:
    line = file.readline()

print("3. First Line:")
print(line)


# 4. READ ALL LINES
with open("story.txt", "r") as file:
    lines = file.readlines()

print("4. All Lines:")
print(lines)


# 5. READ USING FOR LOOP
print("\n5. Reading Line By Line:")
with open("story.txt", "r") as file:
    for line in file:
        print(line.strip())


# 6. APPEND DATA
with open("story.txt", "a") as file:
    file.write("Python is powerful.\n")

print("\n6. New data appended successfully")


# 7. COUNT TOTAL LINES
with open("story.txt", "r") as file:
    lines = file.readlines()

print("7. Total Lines:", len(lines))


# 8. COUNT TOTAL WORDS
with open("story.txt", "r") as file:
    data = file.read()

words = data.split()

print("8. Total Words:", len(words))


# 9. COUNT TOTAL CHARACTERS
print("9. Total Characters:", len(data))


# 10. SEARCH A WORD
search_word = "Python"

if search_word.lower() in data.lower():
    print("10. Word Found:", search_word)
else:
    print("10. Word Not Found")


# 11. WORD FREQUENCY
count = {}

for word in data.lower().split():
    count[word] = count.get(word, 0) + 1

print("\n11. Word Frequency:")
for word in sorted(count):
    print(word, "->", count[word])


# 12. WRITE REPORT INTO ANOTHER FILE
with open("report.txt", "w") as file:
    for word in sorted(count):
        file.write(f"{word} -> {count[word]}\n")

print("\n12. Report generated successfully")


# 13. EXCEPTION HANDLING
try:
    with open("story.txt", "r") as file:
        print("\n13. Exception Handling:")
        print(file.read())

except FileNotFoundError:
    print("File does not exist")

except OSError as e:
    print("File error:", e)


print("\nALL OPERATIONS COMPLETED!")
