#find largest number

# a = [3,5,1,5,10,4,7]
# large = a[0]
# for i in a:
#     if i>large:
#         large = i
# print(large)

#second largest
a = [3,5,1,5,10,4,7]
large = a[0]
sec = None
for i in a:
    if i > large:
        sec = large
        large = i
    elif sec != None and large>i>sec:
        sec = i
    elif sec == None and i<large:
        sec = i
print(sec)












# Tumhare code mein 3 conditions ka kaam:
# 1. if i > large → New largest number find karo.
# 2. elif sec != None and large > i > sec → Existing second largest se bada number find karo.
# 3. elif sec == None and i < large → Second largest ki initial value set karo.