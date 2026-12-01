# WAP to validate the date (take three integer input) i.e. 29-02-2026 

date = int(input('enter the date'))
month = int(input('enter the month'))
year = int(input('enter the year'))

m1 = [1,3,5,7,8,10,12]
m2 = [4,6,9,11]

def valid_date(date, end):
    if 0<date<=end:
        return 'valid'
    return 'invalid'

if year>0:
    if month == 2:
        if (year%4 == 0 and year%100 != 0) or year%400==0:
            print(valid_date(date,29))
        else:
            print(valid_date(date,28))
    elif month in m1:
        print(valid_date(date,31))
    elif month in m2:
        print(valid_date(date,30))
    else:
        print('invalid')
else:
    print('invalid')


# if year > 0:
#     if (year % 4 == 0 and year % 100) or year % 400 == 0:
#         if m == 2:
#             if 0 < date < 30:
#                 print('it is valid')

#     if month in m1:
