def dec_to_bin(n):
    if n == 0:
        return
    dec_to_bin(n // 2)
    print(n % 2, end="")

n = int(input("Enter a decimal number: "))

if n == 0:
    print("Binary: 0")
else:
    print("Binary:", end=" ")
    dec_to_bin(n)