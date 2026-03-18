def palendrom(string,l):
    
    left=0
    right=l-1
    while (left<=right):
        if (string[left]==string[right]):
            left += 1
            right -= 1
        else:
            return "not plllendrome"
    return "pllendrome"
string= input("Enter string: ")
l=len(string)
print(l)
print(palendrom(string,l))
