def add(P,Q):
    return P+Q
def subtract(P,Q):
    return P-Q



print("Please select the operation.")
print("a.add")
print("b.subtract")


choice = input("Please enter choice (a/b):")

num1 = int(input("enter the first number: "))
num2 = int(input("enter the second number: "))

if choice == 'a':
    print(num1, "+", num2, "=", add(num1,num2))
elif choice == 'b':
    print(num1, "-", num2, "=", subtract(num1,num2))
else:
    print("This is an invalid input.")
