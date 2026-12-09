nums = [1,1,2,3,3,4,4]
result = 0
for i in range(0,len(nums)):
    result = nums[i] ^ result
print(result)