n = 5
fact = 1
for i in range(1,n+1):
    fact = fact * i
total_digits = 0
while fact != 0:
    total_digits += 1
    fact = fact // 10
print(total_digits)