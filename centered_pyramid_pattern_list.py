n = int(input("Enter n:"))
pyramid_list = []
for i in range(1,n + 1):
    pyr_str = ""
    for _ in range(n-i):
        pyr_str += " "
    for _ in range(2 * i - 1):
        pyr_str += "*"
    pyramid_list.append(pyr_str)
print(pyramid_list)