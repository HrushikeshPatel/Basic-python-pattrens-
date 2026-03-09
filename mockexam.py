class passwordValidator:
    def validate_password(self ,password):
        try:
            if len(password)>8:
                raise Exception("The password is shorter")
        except Exception:
            print("the password is invalid")
validator = passwordValidator()
print(validator.validate_password("bunny@1223"))

# ########
with (open("t.txt","w") as f) :
    f.write("hello\n")
    f.write("hi\n")
    f.write("bye\n")
with open ("t.txt","a")as f:
    f.write("hellow\n")
    f.write("guys\n")
with open("t.txt","r")as f1:
    data=f1.read()
    print(data)
print(f.closed)

######

























