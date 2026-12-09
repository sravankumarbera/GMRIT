#palindrome check 

a = input("enter a string")

b = a[::-1]

if(b == a):
    print("YES")
else:
    print("NO")