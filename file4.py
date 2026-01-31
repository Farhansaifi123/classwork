a=input("enter your file name : ")

c=int(input("press 1 for read\n press 2 for write\n press 3 for append"))

if c==1:
    x=open(a,'r')
    z=x.read()
    print(z)

elif c==2:
    x=open(a,'w')
    e=input("enter your line : ")
    x.write(e)
   
elif c==3:
    e=input("enter your line : ")
    x=open(a,'a')
    x.write(e)
    
x.close()