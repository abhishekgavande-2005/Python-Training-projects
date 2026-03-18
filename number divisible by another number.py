nums = list(map(int, input("Enter numbers: ").split()))
d = int(input("Enter divisor: "))

result = [x for x in nums if x % d == 0]
print("Divisible numbers:", result)