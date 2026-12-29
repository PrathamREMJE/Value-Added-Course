n = int(input("Enter Number:"))
floyds_triangle_arr = []
current_num = 1
for i in range(1,n+1):
    row = []
    for _ in range(i):
        row.append(str(current_num))
        current_num += 1
    floyds_triangle_arr.append(" ".join(row))
print(floyds_triangle_arr)