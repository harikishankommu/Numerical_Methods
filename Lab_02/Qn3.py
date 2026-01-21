#Comparing numerical stability of direct and rationalized formulas
import math
def direct(x):
    return math.sqrt(x**(2)+1)-x

def rationalized(x):
    return 1/(math.sqrt(x**(2)+1)+x)


for x in range(1,4):
    print("Direct value:",direct(10**(2*x)),"and","Rationalized Value:",rationalized(10**(2*x)))
    
