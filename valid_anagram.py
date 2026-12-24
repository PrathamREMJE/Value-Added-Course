s = input("Enter first string")
t = input("Enter second string")
s_freq = {}
t_freq = {}
for char in s:
    if char in s_freq:
        s_freq[char] += 1
    else:
        s_freq[char] = 1
for char in t:
    if char in t_freq:
        t_freq[char] += 1
    else:
        t_freq[char] = 1
if s_freq == t_freq:
    print("Valid Anagram")
else:
    print("Not a Valid Anagram")