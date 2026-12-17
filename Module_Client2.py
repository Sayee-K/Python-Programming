import Arithematic as AR

def main():
    Value1 = int(input("Enter First number : "))
    Value2 = int(input("Enter Second number : "))

    Ans = AR.Addition(Value1, Value2)
    print("Addition is : ",Ans)

    Ans = AR.Substraction(Value1, Value2)
    print("Substraction is : ",Ans)
    

if __name__ == "__main__":
    main()
