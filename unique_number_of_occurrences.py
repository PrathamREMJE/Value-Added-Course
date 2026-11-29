arr=[1,1,1,2,2,3]
freq = {}
for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
freq_val = list(freq.values())
if len(freq_val) == len(set(freq_val)):
    print("True Unique")
else:
    print("Duplicate Occurence Found")