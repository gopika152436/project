def max(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=c and b>=c:
        return b
    else:
        return c
n1=int(input("Enter a 1st number:"))
n2=int(input("Enter a 2nd number:"))
n3=int(input("Enter a 3rd number:"))
print(max(n1,n2,n3))
