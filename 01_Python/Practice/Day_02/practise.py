#Input username and password.
username, password = input("Enter username and password").split()
if username == 'sravani' and password == 'python123':
    print("Login Successful")
else:
    print("Invalid Credentials")

# improved version of username
#if username.lower() == 'sravani': these all work
#Sravani
#SRAVANI
#sravani
#SrAvAnI