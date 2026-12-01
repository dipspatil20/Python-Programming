# wap to check whether the number is prime or not

n = int(input('enter  the number'))

for i in range(2, n):
    if n%i==0:
        print('not prime')
        break
else:
    print('prime number')



a = int(input('enter the number'))
prime = True
for i in range(2,a):
    if a%i==0:
        prime = False
print(prime)


b = int(input('enter the number'))
if a>1:
    prime =True
    for i in range(2,a):
        if a%i==0:
            prime = False 
    if prime:
        print('prime Number')
    else:
        print('not')
else:
    print('num is lesser than 1')