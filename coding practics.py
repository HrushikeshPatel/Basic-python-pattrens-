## prime Number ##
# import math
# def is_prime(n):
#     if n<=1:
#         return False
#     for i in range(2,int(math.sqrt(n))+1):
#         if n%i==0:
#             return False
#     return True
# n=int(input())
# if is_prime(n):
#     print("Prime Number")
# else:
#     print("Not Prime")

# s=1
# e=10
# for i in range(s,e+1):
#     if i%2==0:
#         print(i)
s=1
e=78
c=0
if s>e:
    print("Invalid Range")
else:
    for i in range(s,e+1):
        if i%11==0:
            c+=1
            print(i)
    if c>0:
        print(i)













