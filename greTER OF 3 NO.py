x=int(input("enter Num1:"))
y=int(input("enter Num2:"))
z=int(input("enter Num3:"))

print(x,y,z)

if (x<z and y<z):
    print("number is greater",z)
if(y<x and z<x):
    print("number is greater",x)
if(x<y and z<y):
    print("number is greater",y)