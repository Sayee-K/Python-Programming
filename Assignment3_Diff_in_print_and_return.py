# def Demo() defines a function which is called as Demo
def Demo():
    print("Jay Ganesh..")

Demo()

# print() is a function which is used to print the string on console
# it will display Jay Ganesh.. on console
# Demo() is a function call it will call the function & run it


# def Addition(value1, value2) defines a function which has two parameters value1 and value2
def Addition(value1, value2):   
    Add = value1 + value2
    return Add

result = Addition(10,20)
print("Addition is : ", result)

# in this function we use return value 
# firstly defined function gets executed and after that it will go to the result variable
# it gives 10 to value1 and 20 to value2 and get return value as 30
# return value is get stored in result variable 
# the last line print() will print the result on console as Addition is : 30