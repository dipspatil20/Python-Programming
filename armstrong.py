def length(n):
    count = 0 
    while n>0:
        n = n//10
        count += 1
    return count

def armstrong(n):
    sum = 0
    l = length(n)
    while n>0:
        digit = n%10
        sum += digit ** l
        n = n//10
    return n==sum

print(armstrong(153))