a = int(input('enter a '))
b = int(input('enter b '))
c = int(input('enter c '))

if a<0 or b<0 or c<0:
    print('cannot enter negative number')
elif (a+b)>c and (a+c)>b and (b+c)>a:
    print('it can form a triangle')
    if a == b == c:
        print('equilateral triangle')
    elif a==b or b==c or c==a:
        print('isosceles triangle')
    else:
        print('scelen traingle')
else:
    print('cannot form a tringle')