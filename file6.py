# a=open("farhan.txt",'r')
# z=a.read()
# print(z)
# a.close()


# a=open("farhan.txt",'w')
# b=input("enter your line : ")
# a.write(b)
# a.close()

a=open("farhan.txt",'a')
b=input("enter your line : ")
a.close()

a=open("farhan.txt",'r')
print(a.readline())
a.close()