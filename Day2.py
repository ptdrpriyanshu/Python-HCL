# Q1
num=int(input("Enter a number:"));

if num%2==0:
    print(num,"is an even number")
else:
    print(num,"is an odd number")


# Q2

num1=int(input("enter number 1:"))

match num1:
    case 1:
        print("happy day")
    case 2:
        print("good day")
    case 3:
        print("great day")
    case 4:
        print("awesome day")
    case 5:
        print("fanstastic day")
    case 6:
        print("excellent day")
    case 7:
        print("wonderful day")
    case _:
        print("invalid input")

# Q3
num2=int(input("enter number 2:"))

for i in range(1,10):
    print(num2,"*",i,"=",num2*i);

# Q4
num3=int(input("enter number 3:"))
sum=0
while num3>0:
    n=num3%10;
    sum=sum+n;
    num3=num3//10;

print("sum of digits is:",sum)

# Q5

marks = [2, 4, 5, 6, 7, 8, 9]

highest = marks[0]

for m in marks:
    if m > highest:
        highest = m

print("Highest marks is:", highest)


#Q6
marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")

elif marks >= 90:
    print("Grade A")

elif marks >= 80:
    print("Grade B")

elif marks >= 70:
    print("Grade C")

elif marks >= 60:
    print("Grade D")

elif marks >= 50:
    print("Grade E")

else:
    print("Fail")



