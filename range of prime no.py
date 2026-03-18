def new_func(num):
    for i in range (2,num+1):
        for j in range(2,i):
            if i % j == 0:
                print("Number is not prime:", i)
                break
        else:
            print("Number is prime:", i)
    
num = int(input("Enter number: "))
new_func(num)