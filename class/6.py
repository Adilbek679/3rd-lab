a = int(input())
b = []
for i in range(a):
    c = int(input())
    b.append(c)
for i in range(a):
    print(b[i])

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
             return False
    return True

primes = list(filter(lambda x: is_prime(x), b))
print("Prime numbers:", primes)