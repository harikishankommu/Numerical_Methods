#sum,difference,product and quotient of two numbers

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

sum=a+b
difference=a-b
product=a*b


print("Sum:",sum)
print("Difference:",difference)
print("Product:",product)
if(b==0):
    print("Quotient: Undefined (division by zero)")
else:
    print("Quotient:",a/b)