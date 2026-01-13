#Checking whether  a root lies between a and b using the condition

def f(x):
    return pow(x,3)-4*x-9

a=float(input("Enter the value of a:"))
b=float(input("Enter the value of b:"))

if f(a)*f(b)<0:
    print("A root lies between a and b")
else:
    print("No root lies between a and b")