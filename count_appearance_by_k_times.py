n = 134649871393199777
k = 3
freq = {}
for digit in str(n):
    if digit in freq:
        freq[digit] += 1
    else:
        freq[digit] = 1
freq_list = []
for num,count in freq.items():
    if count >= k:
        freq_list.append(int(num))
print(sorted(freq_list))
