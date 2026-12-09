with open(r'C:\Users\B.Jeevan\OneDrive\Pictures\Desktop\GMRIT\SEM-04\PYTHON LAB\WEEK 2\numbers.txt','w+') as f:
    
    s = 0
    
    n = int(input("entera number"))
    for i in range(n):
        k = int(input(""))
        f.write(str(k)+"\n")
    f.seek(0)
    a =  f.read()
    a = a.split("\n")
    for i in range(n):
        s = s + int(a[i])
    f.close()
with open(r'C:\Users\B.Jeevan\OneDrive\Pictures\Desktop\result.txt','w+') as r:
    r.write(str(s))
    r.close()