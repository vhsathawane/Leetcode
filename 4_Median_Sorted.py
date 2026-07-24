nums1 = [1,2,3,4,5]
nums2 = [6,7,8,9,10,11,12,13,14,15,16,17]

l = (len(nums1) + len(nums2))

j = 0
k = 0
nums = []

for i in range(0, l):
    if j < len(nums1) and k < len(nums2):
        if nums1[j] > nums2[k]:
            nums.append(nums2[k])
            k = k + 1
        elif nums1[j] == nums2[k]:
            nums.append(nums1[j])
            nums.append(nums2[k])
            j = j + 1
            k = k + 1
        else:
            nums.append(nums1[j])
            j = j + 1
    elif j < len(nums1):
        nums.append(nums1[j])
        j = j + 1
    elif k < len(nums2):
        nums.append(nums2[k])
        k = k + 1
if l%2==0:
    print(f"{nums[l - 1]} + {nums[l - 2]}")
    ans = (nums[int(l/2)-1] + nums[int(l/2)]) / 2
else:
    ans = nums[int(l/2)]
print(nums)
print(l,ans)
# return ans