target=6
nums=[3,2,4]
for i in range(0,len(nums)):
    if target-nums[i] in nums and i!=nums.index(target-nums[i]):
        i2=nums.index(target-nums[i])
        ans=[i,i2]
        break


print(ans)