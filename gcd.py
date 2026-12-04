n1 = 12
n2 = 32
n3 = abs(n1-n2)

minimum = min(n1,n2,n3)

for i in range(1,minimum+1):
    if n1%i == 0 and n2%i == 0:
        gcd = i
print(gcd)