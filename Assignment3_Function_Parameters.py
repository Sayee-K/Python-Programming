# function with parameters
# in this function we give parameters inside the function
# it takes input from user
# when we run this it gives us different outputs when user gives different inputs
# we can reuse it 

def Main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    Ans = No1 + No2

    print("Addition is : ", Ans)

Main()


# function without parameters
# in this function this is not reusable , it does not get input from user 
# without taking any input from user it still run 
# when we run this it gives same output every time 

def Demo():
    print("Jay Ganesh..")

Demo()