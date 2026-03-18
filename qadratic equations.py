a=int(input("enter ax2:"))
b=int(input("enter bx:"))
c=int(input("enter c:"))

d = (b**2 - 4*a*c)   # discriminant

root1 = (-b + d**0.5) / (2*a)
root2 = (-b - d**0.5) / (2*a)

print("First root =", root1)
print("Second root =", root2)