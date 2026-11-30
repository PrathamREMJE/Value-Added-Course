nums = [1,2,3,2,4,5,4]
sum = 0
freq = {}
for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
for key,value in freq.items():
    if value < 2:
        sum += key
print(sum)