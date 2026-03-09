#### question 1 ####
# Use map() with a lambda to add 5 to every element of the following nested
# list [[1, 2], [3, 4], [5, 6]]
# x=[1,2,3,4,5,6]
# b=list(map(lambda a:a+5,x))
# print(b)
l=[[1, 2],[3, 4],[5, 6]]
l1=[]
y=list(map(lambda x: l1.extend(x),l))
print(l1)
l2=list(map(lambda x: x+5,l1))
print(l2)

#### question 2 ####
# Given a dictionary: d = {"apple": 100, "banana": 40, "cherry": 150} . Use
# filter() to keep only the keys whose values are greater than 50.
d = {"apple": 100, "banana": 40, "cherry": 150}
a=dict(filter(lambda d:d[1]>50,d.items()))
print(a)

#### question 3 ####
# Use functools.reduce() with a lambda to find the largest number from a given
# list Dynamically.
from functools import reduce
d=[2,34,22,11,65,87]
largest=reduce(lambda a,b: a if a>b else b,d)
print(largest)

#### question 4 ####
# What happens if the lambda passed to reduce() accepts only one parameter or
# three parameters? Explain the output or error.
# x=[1,3,4,5,6]
# reduce(lambda a:a,x)
# print(x)
# reduce(lambda a,b,c: a+b+c,x)
# print(x)

#### question 5 ####
#  Use map() on a string to convert each character into its ASCII value
# (using ord()). Print the result list.
text= "abcd"
ascii_value = list(map(ord, text))
print(ascii_value)

#### question 6 ####
# Use filter() to remove all vowels from a string and print the final string.
text="pythoncode"
def fun(x):
    if x in ["a", "e","i","o","u"]:
        return False
    return True
a=list(filter(fun, text))
print(a)
print("".join(a))

#### question 7 ####
# Use reduce() to concatenate a list of characters into a single string.
# Example input: ['P', 'y', 't', 'h', 'o', 'n'].
text= ['P', 'y', 't', 'h', 'o', 'n']
s=""
t=reduce(lambda a,b: a+b,text)
print(t)
# print("".join(text))

#### question 8 ####
# Given a list of integers, use map() with id() to print the memory address
# of each element.
# Example: [10, 350, 10, 350, 20] — explain why some addresses repeat.
l=[10, 350, 10, 350, 20]
l1=list(map(lambda x: id(x),l))
print(l1)

#### question 9 ####
# Explain the difference between:map(str, [1, 2, 3])
# map(lambda x: str(x), [1, 2, 3]) Which one is faster and why?


#### question 10 ####
# Given a list of numbers:[5, 10, 15, 20, 25, 30]
# Perform the following in a single pipeline:
# • Use map() to square each number
# • Use filter() to keep only numbers divisible by 5
# • Use reduce() to calculate the sum of remaining numbers
numbers=[5, 10, 15, 20, 25, 30]
r=reduce(lambda a,b: a+b,list(filter(lambda a:a%5==0,list(map(lambda x:x**2,numbers)))))
print(r)









