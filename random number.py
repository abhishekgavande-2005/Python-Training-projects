n = int(input("Enter any number: "))

for i in range(n):
    n = (n * 37 + 11) % 10
    print("Random number:", n)
