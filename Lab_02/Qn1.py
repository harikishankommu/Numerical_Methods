#Determine correct significant digits

import math

def absolute_error(t,a):
    return abs(t-a)

def relative_error(t,a):
    return abs(t-a)/abs(t)

t=float(input())
a=float(input())

count=0
for i in range(1,100):
    if relative_error(t,a)<(1/2)*10**(-i):
        count=count+1
    else:
        break
print(count)