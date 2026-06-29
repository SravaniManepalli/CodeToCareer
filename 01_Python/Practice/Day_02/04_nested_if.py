#marks
marks= int(input("Enter marks: "))
if marks>=90:
    print("A")
elif marks>=75 and marks<=89:
    print("B")
elif marks>=60 and marks<=74:
    print("C") 
elif marks>=35 and marks<=59:
    print("Pass")
else:
    print("Fail") 


#improved version
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")