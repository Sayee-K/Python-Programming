import sys

def main():
    Name = str(input("Enter your name : "))
    Age = int(input("Enter your age : "))
    Marks = float(input("Enter your marks : "))

    print("Name is : ", Name)
    print("Age is : ", Age)
    print("Marks is : ", Marks)

    print(type(Name ))
    print(type(Age))
    print(type(Marks))

    print(id(Name))
    print(id(Age))
    print(id(Marks))

    print(sys.getsizeof(Name))
    print(sys.getsizeof(Age))
    print(sys.getsizeof(Marks))

if __name__ == "__main__":
    main()