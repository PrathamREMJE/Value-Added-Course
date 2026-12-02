n = int(input("Enter the number of rows for the right angle triangle pattern: "))
pattern_list = []
for i in range(1,n+1):
    pattern_list.append("*" * i)
print(pattern_list)

for i in range(n+1):
    print("*" * i)