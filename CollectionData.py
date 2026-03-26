#What are the data stored in the list that is called as List
# myList=["Darshan","Srishail","Rohan",40,"Rahul",40.2,"Karthik","Aditya"]
# print(myList)
# print(myList[0])
# print(myList[-1])
# print(myList[1])
# print(myList[0:5])
# print(myList[1:])
# print(myList[:5])
# print(myList[::-1])
# print(myList[1:4:2])
# print(myList[:])
# myList.append(3)
# print(myList)
# myList[2]="Prajwal"
# print(myList)

#in operator is used check value is present in list or not
# if "Rohan" in myList:
#     print("Yes Rohan is present")
# else :
#     print("Rohan is not present")
#if have to represent the stack or queue is possible by List
# myList.insert(2,"dp")

# myList.remove("Darshan")
# print(myList)
# newList=myList.copy() #Coping the whole list in other list or Cloning
# print(myList)
# print(newList)

#MULTIDIMENTIONAL LIST
# mList=[['Darshan',5],['Patil',4],[30.2]]
# print(mList[0][0])
# print(mList[0][1])
# print(mList[1][0])
# print(mList[1][1])
# print(mList[2][0])

# list1=["Darshan","Patil"]
# print(list1*2)
# list2=[20,30,50]
# print(list1+list2)

#DELETING LIST
# list2=[20,30,50]
# print(list2)
# del list2[2]
# print(list2)
# del list2
# print(list2)

# v=[1,2,3,4,5]
# for i in v:
#     print(i)

#Clear method
# v=[1,2,3,4,5]
# v.clear()
# print(v)

# name="Darshan"
# print(name)
# myname=list(name) # used for List construction
# print(myname)

# v=[1,2,3,4,5]
# v.reverse()
# print(v)

#SORTING METHOD
# my=[3,6,3,7,8,5]
# my.sort()
# print(my)
# my.sort(reverse=True)
# print(my)

# myList=[3,6,3,7,8,5]
# newList=myList
# print(id(myList))
# print(id(newList))

#TUPLE 
# myTuple=("Darshan","Prajwal","DP","Pramod","Akash",23,3.15,88,"Harsh")
# myTuple[2]="D"
# print(myTuple)
# print(myTuple)
# print(type(myTuple))

#MEMBERSHIP OPERATORS
#1. in
#2. not in
# print('a' in "Prashant")
# print('z' not in "Prashant")

# mylist=[3,4,5,6,2]
# print(3 in mylist)

#identity operator is used for compare the address
#There are 2 types of identity operator
#1. Is
#2. Is not
# a=10
# b=10
# c=4
# print(id(a),id(b))
# print(a is b,)
# print(a is not c)

#SET (RANDOM)
# myset={"Darshan","Prajwal","DP","Pramod","Akash",23,3.15,88,"Harsh"}
# print(myset)
# print(type(myset))
# #print(myset[0]) 3it gives you error because it stores in random
# myset.add(60)
# myset.add(0)
# print(myset)
# myset.discard(3) #not gives error even set dont have the this value
# myset.remove(88) #it gives the error if it not exist
# print(myset)

#UNION METHOD
# myset={10,30,50,60}
# yorset={"Darshan","Patil"}
# newset=myset.union(yorset) #combining but randomly
# print(newset)
#Output {'Patil', 50, 10, 'Darshan', 60, 30}

#Intersection return common element
# myset={10,30,50,60}
# yorset={10,70,30,90}
# print(myset.intersection(yorset))
#Output {10, 30} common elements

# myset={10,30,50,60}
# yorset={10,70,30,90}
# print(myset.difference(yorset))
#Output {50, 60} which are present in myset but not present in the yorset

#clear()   WE CAN USE TO CLEAT DATA
#pop() METHOD IS USED TO REMOVE OBJECT
#myset={10,30,50,60}
#print(myset.pop()) #10
#print(myset.clear()) #None

#NESTED IF ELSE
#ACCEPT 3 NUMBERS LIKE a,b,c AND FIND MAX NUMBER
# a=int(input("Enter the  number: "))
# b=int(input("Enter the  number: "))
# c=int(input("Enter the  number: "))
# if a>b :
#     if a>c:
#         print(a)
#     else:
#         print(c)
# else:
#     if b>c:
#         print(b)
#     else:
#         print (c)

# a=int(input("Enter the  number: "))
# b=int(input("Enter the  number: "))
# c=int(input("Enter the  number: "))
# if a<b :
#     if a<c:
#         print(a)
#     else:
#         print(c)
# else:
#     if b<c:
#         print(b)
#     else:
#         print (c)

# mylist=[3,5,8,1,0]
# for i in mylist:
#     print(i)

# for i in range(5):
#     print(i)

# for i in range(1,11):
    
#     print(i*2," ",i*3," ",i* 4," ",i*5," ",i*6," ",i*7," ",i*8," ",i*9," ",i*10)
# print("-----------------------------------------------------------")
# for i in range(1,11):
#     print(i*11," ",i*12," ",i*13," ",i*14," ",i*15," ",i*16," ",i*17," ",i*18," ",i*19," ",i*20)

# username=input("Enter the username: ")
# password=input("Enter the password: ")
# if username==model__dp:
#     if password==Dp123:
#         print("Login succesfully")
#     else :
#         print("Username is wrong")
# else:
#     print("invalid")


# brand = input("Enter your colddrink name either case r in lower case : " )
# brand.lower()
# if brand == "pepsi":
#     print("swag")
# elif brand =="dew" :
#     print("dar age jeet hai")
# elif brand =="thumsup" :
#     print ("teste the thunder")
# else:
#     print("go with your brand")


n1=int(input("Enter the first number: "))
n2=int(input("ENter the second number: "))
n3=int(input("Enter the third number: "))
if n1>n2 and n1>n3:
    print("Biggest number is ",n1)
elif n2>n3:
    print("Biggest number is ",n2)
else:
    print("Biggest number is ",n3)