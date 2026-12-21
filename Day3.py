
# Q1 - List Operations

my_list = []

my_list.append("Priyanshu")
my_list.append("Nitesh")
my_list.append("Aman")
my_list.append("Nitesh")
my_list.append("Ram")
my_list.append("Nitesh")

my_list.insert(2, "Rahul")
my_list.pop()

print(my_list.count("Nitesh"))
print(my_list.count("Aman"))

my_list.reverse()
my_list.sort()

print(my_list)


# Q2 - Print list, size and index 2

print(my_list)
print(len(my_list))
print(my_list[2])


# Q3 - Remove names starting with N

student = [name for name in my_list if not name.startswith("N")]

print(student)


# Q4 - HashSet and TreeSet equivalent

hash_set = set(student)
print(hash_set)

tree_set = sorted(hash_set)
print(tree_set)
