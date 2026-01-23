#Harmonic Sum

def forward_harmonic_sum(n):
    result=0
    for i in range(1,10**n):
        term=1/n
        result+=term
    return result

def reverse_harmonic_sum(n):
    result=0
    for i in range(1,10**n):
        term=1/n
        result+=term
    return result


        