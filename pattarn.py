# for i in range(1,5):
#     print('* ' *i)

# * 
# * * 
# * * * 
# * * * *

# --------------------------------------------------------------

# for i in range(1,5):
#     for j in range(i):
#         print('* ', end='')
#     print()

# * 
# * * 
# * * * 
# * * * *

# ----------------------------------------------------------

# n = 5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print('  ', end='')
#     for j in range(i):
#         print('* ', end='')
#     print()

#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 

# --------------------------------------------

# n = 5
# for i in range(0,n):
#     for j in range(i):
#         print('  ', end='')
#     for j in range(n-i):
#         print('* ', end='')
#     print()

# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         *

# ------------------------------------------

# n = 5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(' ', end='')
#     for j in range(i):
#         print('* ', end='')
#     print()

#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 

# -----------------------------------------------

# n = 5
# for i in range(0,n):
#     for j in range(i):
#         print(' ', end='')
#     for j in range(n-i):
#         print('* ', end='')
#     print()

# * * * * * 
#  * * * * 
#   * * * 
#    * * 
#     *

# ----------------------------------------------

# n = 4   
# for i in range(1,n+1):
#     for j in range(n-i):
#         print('  ', end='')
#     for j in range(i):
#         print(chr(64+i), end=' ') 
#     print()


#       A 
#     B B 
#   C C C 
# D D D D 

# -----------------------------------------------

# n = 4   
# for i in range(1,n+1):
#     for j in range(n-i):
#         print('  ', end='')
#     for j in range(1, i+1):
#         print(chr(64+j), end=' ')
#     for j in range(i-1, 0, -1):
#         print(chr(64+j), end =' ')
#     print()

#       A 
#     A B A 
#   A B C B A 
# A B C D C B A

# ---------------------------------------------\



# n = 4
# for i in range(1,n+1):
#     for j in range(n-i):
#         print('  ', end='')
#     for j in range(1,i+1):
#         print('+ ', end='')
#     for j in range(i-1,0,-1):
#         print('# ', end='')
#     print()
# ------------------------------------------
# n = 5

# # Upper half
# for i in range(1, n+1):

#     for j in range(n-i):
#         print(' ', end='')

#     # Increasing alphabets
#     for j in range(1, i+1):
#         print(chr(64+j), end='')

#     # Decreasing alphabets
#     for j in range(i-1, 0, -1):
#         print(chr(64+j), end='')

#     print()
# # Lower half
# for i in range(n-1, 0, -1):

#     for j in range(n-i):
#         print(' ', end='')

#     # Increasing alphabets
#     for j in range(1, i+1):
#         print(chr(64+j), end='')

#     # Decreasing alphabets
#     for j in range(i-1, 0, -1):
#         print(chr(64+j), end='')

#     print()

#     A
#    ABA
#   ABCBA
#  ABCDCBA
# ABCDEDCBA
#  ABCDCBA
#   ABCBA
#    ABA
#     A