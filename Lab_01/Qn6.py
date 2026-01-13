from Qn5 import factorial

def series(x,n):
    e=1
    for i in range(1,n):
        e+=(pow(x,n))/factorial(n)
    return e
  
x=int(input("Enter the value of x:"))
n=int(input("Enter the value of n:"))

print("Result:",series(x,n))