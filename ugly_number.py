n = 14  
if n <= 0:
    print("False")
for factor in [2,3,5]:
    while n % factor == 0:
        n //= factor
if n == 1:
    print("True Ugly Number")
else:
    print("False")