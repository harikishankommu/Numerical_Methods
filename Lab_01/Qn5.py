#Factorial of n
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result

n=int(input("Enter the n value:"))
print(f"Factorial of {n} is : {factorial(n)}")