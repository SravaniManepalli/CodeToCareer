num = int(input("Enter value"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("Zero")

n1, n2 = map(int, input().split())
if n1>n2:
    print("First Number is Greater")
elif n1<n2:
    print("Second Number is Greater")
else:
    print("Both are Equal")

#salary program
salary = int(input("Enter salary: "))
if salary>=100000:
    print("Manager")
elif salary>=60000:
    print("Senior Employee")
elif salary>=30000:
    print("Employee")
else:
    print("Intern")