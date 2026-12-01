def perfect(n):
    sum = 0
    for i in range(1,n):
        if n%i==0:
            sum += i
    return sum == n

# print(perfect(6))
# print(perfect(7))

x = 1
count = 0
n = int(input('enter the number'))
while count<n:
    if perfect(x):
        count += 1
        print(x)
    x += 1

#second method

# n = int(input('enter the number'))
# res = 0
# i = 1
# while i<n:
#     if n%i == 0:
#         res += i
#     i+=1
# print('perfect' if res==n else 'not perfect')