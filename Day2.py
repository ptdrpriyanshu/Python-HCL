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






class BankAccount:

    # 1. Private fields
    accountCount = 0

    def __init__(self, accountNo, holderName, balance):
        self.__accountNo = accountNo
        self.__holderName = holderName
        self.__balance = balance

        BankAccount.accountCount += 1

    # 2. Getters
    def getAccountNo(self):
        return self.__accountNo

    def getHolderName(self):
        return self.__holderName

    def getBalance(self):
        return self.__balance

    # 3. Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful:", amount)
        else:
            print("Invalid deposit amount!")

    # 4. Withdraw method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print("Withdrawal successful:", amount)

    # 5. Display method
    def display(self):
        print("Account No:", self.__accountNo)
        print("Holder Name:", self.__holderName)
        print("Balance:", self.__balance)
        print("----------------------")


# Main program

# Creating 3 objects
a1 = BankAccount(101, "Priyanshu", 5000)
a2 = BankAccount(102, "Rahul", 3000)
a3 = BankAccount(103, "Aman", 2000)

# Display account details
a1.display()
a2.display()
a3.display()

# Deposit testing
a1.deposit(1000)
a1.deposit(-500)

# Withdrawal testing
a1.withdraw(2000)
a1.withdraw(10000)
a1.withdraw(-100)

# Final balance
print("Final Balance:", a1.getBalance())

# Total accounts created
print("Total Accounts:", BankAccount.accountCount)
