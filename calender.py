year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

# Days in months
days = [31,28,31,30,31,30,31,31,30,31,30,31]

# Check leap year
if (year%4==0 and year%100!=0) or (year%400==0):
    days[1] = 29

# Zeller's formula to find first day of month
m = month
y = year

if m < 3:
    m = m + 12
    y = y - 1

q = 1
k = y % 100
j = y // 100

h = (q + (13*(m+1))//5 + k + k//4 + j//4 + 5*j) % 7
day = (h + 6) % 7   # 0=Sunday

print("Sun Mon Tue Wed Thu Fri Sat")

# Space before first date
for i in range(day):
    print("    ", end="")

# Print dates
for d in range(1, days[month-1]+1):
    print(f"{d:3} ", end="")
    if (d + day) % 7 == 0:
        print()