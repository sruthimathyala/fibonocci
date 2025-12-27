def fibonocci(n):
    if n==0:
        return 0
    if n==1:
        return 1 
    total=fibonocci(n-1)+fibonocci(n-2)
    return total
n=int(input())
print(fibonocci(n))