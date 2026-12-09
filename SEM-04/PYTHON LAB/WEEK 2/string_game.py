a = input("enter a string: ").lower()
b = []
for i in a:
    if(i in b):
        continue
    else:
        b.append(i)
if(len(b)%2 == 0):
    print("PLAYER 2 WINS")
else:
    print("PLAYER 1 WINS")
