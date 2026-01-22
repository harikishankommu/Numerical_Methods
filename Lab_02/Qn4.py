#direct computation and Taylor expansion

import math

def direct(x):
    return math.log(1+x)-x


def taylor(x):
    result=0
    for i in range(2,10):
        term=((-1)**i)*(x**i/i)
        result+=term
    
    return result

x_values = [10**-2, 10**-5, 10**-8]
    
print(f"{'x':<10} | {'Direct Computation':<25} | {'Taylor Expansion':<25}")
print("-" * 65)

for x in x_values:
    d_res = direct(x)
    t_res = taylor(x)
    print(f"{x:<10.0e} | {d_res:<25.20e} | {t_res:<25.20e}")
        
        