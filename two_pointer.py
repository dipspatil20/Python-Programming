# nums = [1,2,8,6,9,4,3]
# target = 9
# # output = [(1,8),(6,3)]
# out = []

# for i in range(len(nums)):
#     for j in range(i+1, len(nums)):
#         if (nums[i]+nums[j]) == target:
#             out.append((nums[i], nums[j]))
# print(out)

# ------------------------------------------------

# for i in nums:
#     for j in nums:
#         if i+j == target:
#             out.append((i,j))
# print(out)
# [(1, 8), (8, 1), (6, 3), (3, 6)]

# -------------------------------------------------

nums = [1,2,8,6,9,4,3]
target = 9
out = []
seen = set()

for i in range(len(nums)):
    if (target-nums[i]) in seen:
        out.append((target-nums[i], nums[i]))
    seen.add(nums[i])
    # print(seen)
print(out)

# --------------------------------
# duplicate vlaue

nums = [1,2,8,6,9,4,3,6]
target = 9
out = []
seen = set()

for i in range(len(nums)):
    if (target-nums[i]) in seen:
        out.append((target-nums[i], nums[i]))
        seen.remove(target-nums[i])
        continue
    seen.add(nums[i])
    print(seen)
print(out)