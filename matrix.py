a = [[1,2,3,4],
     [4,5,6]]
b = [[11,22,33,4],
     [44,55,66]]

def value_same(m1,m2):
    if len(m1)==len(m2) and len(m1)>0:
        for i in range(len(m1)):
            if len(m1[i]) != len(m2[i]):
                return False
        return True
    else:
        return False
print(value_same(a,b)) #--> true

if value_same(a,b): # if true:
    res = []
    for i in range(len(a)):   
        res.append([])         
        for j in range(len(a[i])):  
            res[i].append(a[i][j] + b[i][j])
    print(res)
