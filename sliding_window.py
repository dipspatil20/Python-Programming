# a = 'hello'
# d = ''
# for i in a:
#     d = i+d
# print(d)


# for i in a:
#     for j in a:
#         print(i, end='')

# -----------------------------------------------------------------


# a = 'hello this is python'

#Brute Force + Nested Loops + Set + Early Break: Checks substrings from each starting position using a set, stops when a duplicate character is found, and stores the longest non-repeating substring.



a = 'abcdaec'
m = ''
n = len(a)
for i in range(n):
    seen = set()
    for j in range(i,n):
        if a[j] in seen:
            break
        seen.add(a[j])
    else:
        j = n

    if len(m) < len(a[i:j]):
        m = a[i:j]

    if j == n:
        break
print(m)


# ------------------------------------------------------------
#1. Sliding Window + Two Pointers + Dictionary: Uses two pointers and a dictionary to track character positions, handle duplicates, and find the longest substring without repeating characters.

# a = 'abbcdecab'
# m = ''
# i = j = 0
# d = {}
# while j < len(a):
#     if a[j] in a[i:j]:
#         if len(m) < len(a[i:j]):
#             m = a[i:j]
#             i = d[a[j]] + 1
#     d[a[j]] = j
#     j += 1
# if len(m) < len(a[i:j]):
#     m = a[i:j]
# print(m)


# ------------------------------------------------------

#2. Brute Force + Nested Loops + Set: Checks all possible substrings using nested loops and a set to find the longest substring without repeating characters.

# a = 'abbcdecab'
# m = ''

# for i in range(len(a)):
#     seen = set()

#     for j in range(i, len(a)):
#         if a[j] in seen:
#             break

#         seen.add(a[j])

#         if len(m) < len(a[i:j+1]):
#             m = a[i:j+1]

# print(m)

#------------------------------------------------------------
# Sliding Window + Two Pointers + Dictionary: Uses two pointers and a dictionary to track the last positions of characters and find the longest substring without repeating characters in linear time, O(n).

a = 'abbcdecab'
i = j = 0
m ='' 
d = {}
while j <len(a):
    if a[j] in a[i:j]:
        i = d[a[j]] + 1  
    d[a[j]] = j
    j += 1
    if len(m) < len(a[i:j]):
        m = a[i:j]
print(m)

# ---------------------------------------------------------------
# wap to find longest non repeating collection in list

# a = ['qwer','qwer', 'ghg','abc','ghg','abc']
# i = j = 0
# m ='' 
# d = {}
# while j <len(a):
#     if a[j] in a[i:j]:
#         i = d[a[j]] + 1  
#     d[a[j]] = j
#     j += 1
#     if len(m) < len(a[i:j]):
#         m = a[i:j]
# print(m)

