a = int(input("Enter a: "))
b = int(input("Enter b: "))

gcd = a
temp = b
while temp:
    gcd, temp = temp, gcd % temp

lcm = (a*b)//gcd
print("LCM:", lcm)