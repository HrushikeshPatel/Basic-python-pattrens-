# Write a Python program using a context manager (with) to open a text file in
# read mode, read the entire content using read(), and print the number of
# characters in the file.
from idlelib.browser import file_open

with open("s.txt","r") as f:
    context=f.read()
print(context)
print(len(context))

#Write a program that opens a file using a context manager, reads all lines
#using readlines(), and prints only the lines that contain more than 10
#characters.
with open("s.txt","r") as k:
    context=k.readlines()
for i in context:
    if len(i)>10:
        print(i,end="")

#Write a program that creates a file and writes 3 lines using write(), reopens
#the same file in append mode, appends 2 more lines, and finally reads and prints
#the complete file content.
# with open("w.text","w")as d:
#     context=[f.write("hi\n"),f.write("brother\n"),f.write("Namaste\n")]
# print(context)
# with open("w.text","a") as d1:
#     c=d1.write("hello\n"),d1.write("okk")



#Write a program that opens a file in read mode, reads the first 10 characters,
#prints the current cursor position using tell(), moves the cursor back to the
#beginning using seek(0), and reads the full content again.
# f=open("s.text","r")
# print(f.read(10))
# print(f.tell())
# f.seek(0)
# print(f.tell())
# print(f.seek())

#Create a custom context manager using a class that opens a file in write mode
#in the __enter__ method, writes a line to the file, closes the file in the
#__exit__ method, and properly prints or logs any exception information received
#in __exit__.
# class contextmanager:
#     def  __init__(self,filename):
#         self.filename=filename
#         self.filename ="none"
#     def  __enter__(self):
#         self.filename=open(self.filename,"w")
#         self.filename.write("file is not working")
#         return self.filename
#     def  __exit__(self, exc_type, exc_val, exc_tb):
#         if exc_type:
#             print(" ")
#             print(exc_tb)
#             print(exc_val)
#         return True
#     with contextmanager("m.text")as k:
#         f.write("working")


#Create a custom context manager using @contextmanager from the contextlib
#module that opens a file, yields the file object, and ensures the file is closed
#even if an exception occurs.
from contextlib import contextmanager
@contextmanager
def open_file(filename,mode):
    f=open(filename,mode)
    try:
        yield f
    finally:
        f.close()
with open_file("m.text","r")as e:
    context=e.read()
    print(context)

#Write a program using a context manager that opens a file in read mode, uses a
#loop to read the file in small chunks (for example, 5 characters at a time),
#prints the cursor position after each read using tell(), uses seek() to move to
#a specific position, and continues reading from there.
with open("s.txt","r") as f:
    while True:
        context=f.read(5)
        if not context:
            break
        print(context)
        print(f.tell())
    f.seek(12)






















