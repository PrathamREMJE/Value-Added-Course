n = int(input("Enter a number to check if it is an ugly number: "))
if n <= 0:
    print("False")
for factor in [2,3,5]:
    while n % factor == 0:
        n //= factor
if n == 1:
    print("True Ugly Number")
else:
    print("False")