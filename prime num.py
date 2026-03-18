
def new_func(num):
    for j in range(2, num):
        if num % j == 0:
            print("Number is not prime:", num)
            break
    else:
        print("Number is prime:", num)
    
num = int(input("Enter number: "))
new_func(num)