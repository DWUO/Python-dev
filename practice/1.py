n = int(input("Enter integer: "))
temp = abs(n)
even_sum = 0
rev = "" if temp > 0 else "0"

while temp > 0:
    d = temp % 10
    if d % 2 == 0:
        even_sum += d
    rev += str(d)
    temp //= 10

print("Even digit sum:", even_sum)
print("Reversed digits:", rev)