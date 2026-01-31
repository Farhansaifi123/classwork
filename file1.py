# x=open("note.txt","r")
# z=x.read()
# print(z)
# x.close()
# a=input("Enter name : ")
# if a in z:
#     print("yes exist")
# else:
#     print()
file=open("note.txt","r")
print("name",file.name)#for find file name
print("name",file.mode)#for find file mode
file.close()
