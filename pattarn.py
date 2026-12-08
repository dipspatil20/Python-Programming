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

# n = 9
# for i in range(1,n,2):
#     for j in range(n-i):
#         print(' ', end='')
#     for j in range(i):
#         print('* ', end='')
#     print()

#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 

# ----------------------------

# i =1
# n = 6
# while i<=n:
#     if i%2 != 0:
#         for i in range(1,n):
#             print(' ', end='')
#         for j in range(i):
#             print('* ', end='')
#         print()
#     i+=1

# --------------------------------------------------------------

# n = 4
# for i in range(1,n+1):
#     for j in range(n-i):
#         print('  ', end='')
#     for j in range((i*2)-1):
#         print('* ', end='')
#     print()

#       * 
#     * * * 
#   * * * * * 
# * * * * * * * 

# ------------------------------------------------------

# n = 4
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(' ', end='')
#     for j in range(i):
#         print('* ', end='')
#     print()

#    * 
#   * * 
#  * * * 
# * * * * 

# --------------------------------------
# print the square pattern  (multiplication trick), f-string formattar

# n = 5
# for i in range(n):
#     for j in range(n):
#         print('* ', end='')
#     print()

# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * *    

# -----------------------------------------------------

# n = 7
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == j:
#             print('* ', end='')
#         elif i == 1 or i ==n:
#             print('* ', end='')
#         elif j == 1 or j ==n:
#             print('* ', end='')
#         elif i == ((n-j)+1):
#             print('* ', end='')
#         else:
#             print('  ', end='')
#     print()

# * * * * * * * 
# * *       * * 
# *   *   *   * 
# *     *     * 
# *   *   *   * 
# * *       * * 
# * * * * * * *

# -----------------------------------------------------------

# n = 5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if (i in (1,n) or j in (1,n) or i == j or i == n-j +1 ):
#             print('* ', end='')
#         else:
#             print('  ', end='')
#     print()
# * * * * * 
# * *   * * 
# *   *   * 
# * *   * * 
# * * * * * 

# ----------------------------------------------------

# b = '⬛'
# w = '🔲'
# n = 8
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if (i+j)%2 == 0:
#             print(w,end='')
#         else:
#             print(b, end='')
#     print()

# 🔲⬛🔲⬛🔲⬛🔲⬛
# ⬛🔲⬛🔲⬛🔲⬛🔲
# 🔲⬛🔲⬛🔲⬛🔲⬛
# ⬛🔲⬛🔲⬛🔲⬛🔲
# 🔲⬛🔲⬛🔲⬛🔲⬛
# ⬛🔲⬛🔲⬛🔲⬛🔲
# 🔲⬛🔲⬛🔲⬛🔲⬛
# ⬛🔲⬛🔲⬛🔲⬛🔲

# ----------------------------------------

# n = 4
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(' ', end='')
#     for j in range(i):
#         print('* ', end='')
#     print()
# for i in range(1,n):
#     for j in range(i):
#         print(' ', end='')
#     for j in range(n-i):
#         print('* ', end='')
#     print()

#    * 
#   * * 
#  * * * 
# * * * * 
#  * * * 
#   * * 
#    * 

# n = 4
# for i in range(1,n+1):
#     for j in range(i):
#         print(chr(65+j), end='')
#     print('')

# A
# AB
# ABC
# ABCD