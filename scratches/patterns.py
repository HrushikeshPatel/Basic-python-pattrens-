n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        a=n+2-i
        for j in range(1,n-i+2):
            print(a-j,end=" ")
        print()
########################################################################
n=int(input())
s=int(input())
c=s
if n<=0 and s%2==0:
    print("Invalid Inputs")
elif n<=0:
    print("Invalid Row Value")
elif s%2==0:
    print("Invalid Starting Value")
else:
    for i in range(1,n+1):
        sum=0
        for j in range(1,i+1):
            print(s,end=" ")
            sum=sum+s
            s=s+2
        print("@",sum,"-",end=" ")
        if sum%2==0:
            print("Even")
        else:

            print("Odd")
########################################################################
n = int(input())
n = abs(n)
c = 2
if n <= 0:
    print("Invalid Input")
else:
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(c, end=" ")
            c = c + 2
        c = c - 1
        print()

########################################################################
n = int(input())
if n <= 0:
    print("Invalid Input")
else:
    for i in range(1, n + 1):
        for j in range(1, n - i + 2):
            print(n - j + 1, end=" ")
        print()

########################################################################
n=int(input())
c=100
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(c,end=" ")
            c=c+100
        print()
########################################################################
n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        for j in range(1,i+1):
            if i%2==0:
                print("#",end=" ")
            else:
                print("@",end=" ")
        print()
################################################################
n=int(input())
c=1
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(c,end=" ")
            c=c+2
        print()
##############################################################




