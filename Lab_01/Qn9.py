# Python program to generate equally spaced points between a and b and compute f(x) for each point

def f(x):
    return pow(x,3)-4*x-9

a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
n=int(input("Enter the number of intervals:"))

h=(b-a)/n

print("x\t\tf(x)")
for i in range(n + 1):
    x = a + i * h
    print(f"{x:.4f}\t{f(x):.4f}")