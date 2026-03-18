num = int(input("Enter range number: "))
for i in range (1,num+1):
    print("*" *i)

num1= int(input("Enter range number: "))
for i in range (1,num1+1):
    for j in range(i):
        print("1",end=" ")
    print()

num= int(input("Enter range number: "))
n=1
for i in range (1,num+1):
    for j in range (i):
        print(n,end=" ")
        n+=1
    print()
   
num= int(input("Enter range number: "))
ch="A"
for i in range (1,num+1):
    for j in range (i):
        print(ch,end=" ")
        ch=chr(ord(ch)+1)
    print()

num1= int(input("Enter range number: "))
for i in range (1,num1+1):
    print("1  "*num,end="")
    print()
   
num1= int(input("Enter range number: "))
for i in range (1,num1+1):
    for j in range (i):
        if (j==1 or i==num):
            print("1 "*num,end="")
        else:
            print("1 ",end="")
    print()

    
    