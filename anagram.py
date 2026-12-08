# print({'h':1,'a':2} == {'h':1,'a':2})

a1 = 'listen'
a2 = 'silent'

d1 = {}
d2 = {}
for i in a1:
    if i in d1:
        d1[i]+=1
    else:
        d1[i]=1

for i in a2:
    if i in d2:
        d2[i]+=1
    else:
        d2[i]=1

if d1==d2:
    print('anagram')
else:
    print('not anagram')


# -------------------------------------------------------------


def freq_counter(s):
    d= {}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    return d

if freq_counter(a1) == freq_counter(a2):
    print('anagram!')
else:
    print('not anagram!')

# using sorting

