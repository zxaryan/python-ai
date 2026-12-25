n = 17

if n <=1:
    print("Invalid")

else:
    isPrime = True
    for i in range(2,int(n/2)+1):
        if(n%i==0):
            isPrime = False
            break
    if isPrime: 
        print("Prime")
    else: 
        print("Not Prime") 
 

import math

def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False  
    return True

n = 17

if is_prime(n):
    print(f"{n} is a prime number.")
else:
    print(f"{n} is not a prime number.")
