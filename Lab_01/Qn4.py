#Abslute error and Relative error calculation

T=int(input("Enter T value:"))
A=int(input("Enter A value:"))


print("Absolute_Error:",abs(T-A))


if(T==0):
    print("Undefined (division by zero)")
else:
    print("Relative_Error",abs(T-A)/abs(T))
    
    

