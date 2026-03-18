n = int(input("Enter any year: "))
if (n%4==0 and n%100 !=0) or (n%400==0):
    print("year is leap year")
else :
    print("year is not leap year")
