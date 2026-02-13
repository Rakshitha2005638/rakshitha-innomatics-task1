username="admin"
password=1234
entered_username=input("enter username:")
entered_password=int(input("enter password"))
if username==entered_username and password==entered_password:
    print("login succesful")
else:
    print("invalid credentials")