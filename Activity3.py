def addittion(p,q):
    return p+q

def subtraction(p,q):
    return p-q

def multiplication(p,q):
    return p*q

def division(p,q):
    return p/q

print("Please select an Option")
print("A.Addition")
print("B.Subtraction")
print("C.Multiplication")
print("D.Division")
choice = input("Please enter A/B/C/D : ")
num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))
if choice=="A":
    print(num1,' + ',num2,' = ',addittion(num1,num2))
elif choice=="B":
    print(num2,' - ',num2,' = ',subtraction(num1,num2))
elif choice=="C":
    print(num2,' * ',num2,' = ',multiplication(num1,num2))
elif choice=="D":
    print(num2,' / ',num2,' = ',division(num1,num2))
else:
    print("Not Defined Value")