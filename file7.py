a=input("enter your file name : ")

c=int(input("press 1 for insert \n press 2 for delete"))
if c==1:
    x=open(a,'w')
    e=input("enter your line : ")
    x.write(e)    

if c==2:
    x=open(a,'w')
    x.close()
    print("data deleted")
