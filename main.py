try:
    num1=int(input("enter the number 1 :"))
    num2=int(input("enter the number 2 :"))
    
    print("What Kind of Operation do you want to perform.\nPress + for addition\nPress - for subtraction\nPress * for multiplication\nPress / for division")
    O=input("enter Operation: ")
    match O:
        case "+":
            print(f"The Result is : {num1+num2}")
        case "-":
            print(f"The Result is : {num1-num2}")
        case "*":
            print(f"The Result is : {num1*num2}")
        case "/":
            if num2==0:
                raise ZeroDivisionError
            print(f"The Result is : {num1/num2}")
        case _:
            print("Please enter the proper operation to Perform")

except ZeroDivisionError:
    print("Division by Zero is not allowed")

except Exception as e:
    print("enter the valid operation for num1 and num2 ")
