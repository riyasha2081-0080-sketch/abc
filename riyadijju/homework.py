# num1=int(input("enter the number:"))
# num2=int(input("enter the second number:"))
# sum=num1+num2
# print("the sum is",sum)

# age=int(input("Enter the age"))
# if (age>18):
#     print("the person is adult")
# else:
#     print("the person is teenager")

# #without nested loop
# x=5
# if x>0 and x<10:
#    print("X is a positive single digit number")
# elif x>0 and x>10:
#    print("X is positve but not a singke digit number")
# else:
#     print("X is not a positive number")

#question1
#get sum of numbers from 0 to 20 using while

# i=0
# sum=0
# while i<=10:
#     sum=sum+i
#     i += 1
#     print(sum)

#question2
#get the sum of even numbers from 10 to 20 while using 
# i=10
# sum=0
# while i<=20:
#     if i % 2 == 0:
#         sum = sum+i
#        i += 1
# #     print (sum)
# for r in range(6): 
#     for c in range (r):
#         print(c+1,end="")
#     print()

#matrix
# matrix=[
#     [0,1,2],
#     [3,4,5],
#     [7,8,9]
# ]
# result=0
# print(matrix[0][0])
# print(matrix[1][1])
# print(matrix[2][2])

# for x in matrix:
#   result=result+sum(x)

# print(result)


#ascending and descending order
# numbers=[1,2,3,4,5,6,7,8]
# numbers.sort(reverse=True)
# print(numbers)

# #A-z and z-a sort
# fruits=["Zoo","cat","apple","ball","banana","frog","dog"]

# fruits.sort(reverse=True)
# print(fruits)

#copy
# lst1=[1,2,3]
# lst2=lst1
# print("lst1",lst1)
# print("lst2",lst2)

# lst1.append(4)
# print("after append lst1",lst1)
# print("after lst2",lst2)

#list comprehension

# fruits=["apple","banana","cherry","pine","orange"]

# output=[]
# for x in fruits:
#     print(x)
#     if'a' in x:
#         output.append(x)
# print(output)

# numbers=[1,2,3,4,5]
# # #output=["odd","even","odd","even","odd"]

# # output= ["even" id x%2==0 else "odd" for x in numbers]
# # print(output)

# #output=["odd","even","odd","even","odd"]

# output=["even" if x%2==0 else "odd" for x in numbers]
# print(output)



# #When there is no conditon, list comprehension is below

# fruits=["apple","banana","cherry","pine","orange"]

# #output=['APPLE', 'BANANA', 'CHERRY', 'PINE', 'ORANGE']

# output=[x.upper() for x in fruits]
# print(output)


# ##########################################################

# #empty list

# lst=[]
# print(type(lst))
# #single value in list
# lst=[1]
# print(type(lst))

# #empty tuple
# numbers=(1,2,3,4,5)
# num=(1,)
# num2=()
# num1=(1)

# print(type(numbers))
# print(type(num))
# print(type(num2))
# print(type(num1))


# #add/ remove/ update in tuple

# number=(1,2,3)

# lst=list(number) #tuple to list
# print(lst)
# lst.append(4)
# print(lst)

# number=tuple(lst) #list to tuple


# # tup=(1,2,3,4,5,6,7,8,9)

# # x,y,*z = tup
# # print(x)
# # print(y)


# tup=(1,4)
# x,*y,z=tup
# print(x)
# print(y)
# print(z)

# #set1

# set1={1,0,True,False,2,4}
# print(set1)
# #print(set1)

# set1={"a","b","c","d","e","a"}
# print(set1)

# set1={1,0,True,False,2,4}  #It takes 1 and 0 & True and False as same
# print(set1)

# lst=[] #Empty lsit

# tup=() #Empty Tuple

# set1={}
# print(type(set1))  #Dictionary

# set1=set()
# print(type(set1))  #Empty Set



# set1={1,3,4,5,2,2}
# set1.add(2)
#Dictionary with initial V
# my_dict = {
#     "name":"Alice",
#     "age":30,
#     "city":"New York"
#     }