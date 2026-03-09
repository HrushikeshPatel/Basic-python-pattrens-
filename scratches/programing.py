import math
def isprime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
n = int(input())
primes = []
num = 2
# generate required primes
while len(primes) < n*(n+1)//2:
    if isprime(num):
        primes.append(num)
    num += 1
k = 0
for i in range(1, n+1):
    for j in range(i):
        print(f"{primes[k]:<5}", end="")   # fixed spacing
        k += 1
    print()
    
