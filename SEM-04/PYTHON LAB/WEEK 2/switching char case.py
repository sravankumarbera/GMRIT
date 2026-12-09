# switching lower into upper and vice-versa for a given string 

a = input("enter a  string ")
b = ""
for i in a:
    if(i.isupper()):
        b = b+i.lower()
    else:
        b = b + i.upper()
print(b)