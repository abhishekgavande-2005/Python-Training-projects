x1=int(input("enter side 1:"))
x2=int(input("enter side 2:"))
x3=int(input("enter side 3:"))

temp=(x1+x2+x3)/2
x=(temp*(temp-x1)*(temp-x2)*(temp-x3))**0.5
print(x)
