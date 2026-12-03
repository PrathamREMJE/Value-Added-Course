n = int(input("Enter the number of rows: "))
pattern_list = []
for i in range(1,n+1):
    row = ""
    for j in range(1,i+1):
        if j == 1:
            row += str(j)
        else:
            row += " " + str(j)
    pattern_list.append(row)
print(pattern_list)