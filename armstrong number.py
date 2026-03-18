'''def fibonacci(n):
    i=10
    digit=n%i
    tens=n//i
    digit2=tens%i
    digit3=tens//i
    print(digit3,digit2,digit)
    x=digit**3
    y=digit2**3
    z=digit3**3
    sum=x+y+z
    if(sum==n):
        print("armstrog number",n)
    else:
        print("nnumber is not armstrong",n)

n = int(input("Enter number of terms: "))
fibonacci(n)'''
n = int(input("Enter number: "))

digits = str(n)
print(digits)
power = len(digits)
print(power)
total = 0
for d in digits:
    print(int(d))
    total += int(d) ** power
    print(total)

if total == n:
    print("Armstrong number")
else:
    print("Not Armstrong number")