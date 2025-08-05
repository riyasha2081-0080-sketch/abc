# #replace
# s = "Hello World"

# s =s.replace("World","Python")

# print(s)

# #lower

# s = "Hello World"

# print(s.lower())

# #upper

# s = "Hello World"
# print(s.upper())

# #title

# s = "Hello World"
# print(s.title())

# #lstrip

# s = "      Hello World"
# print(s.lstrip())

# #rstrip

# s = "  Hello World   "
# print(s.rstrip())

# #strip
# s = "   Hello World   "
# print(s.strip())

# #split

# #join

# s = ['Hello','World']
# print("%".join(s))

# num1=int(input("Enter the number1:"))
# num2=int(input("Enter the second number:"))

# result=num1+num2
# print("sum of {} + {} is".format(num1,num2),result)

# #list of integers
# number=[1,2,3,4,5]

# #a list of strings
# fruits=['apple','banana','cherry','mango']
# print(fruits.count(a=1))

# #creating a mixed type of list
# mixed_list=[10,'hello',True,3.14]

# print(number[2])
# print(fruits[0])
# print(mixed_list[3])

# name="aabbcccccddd"
# print(name.count("a"))

# # #a list of string
# fruits=['apple','banana','cherry','mango']
# #   for x in fruits:
# #    counter = x.lower().count("a")
# #    if counter == 1:
# #      print(x)

# #changing an element
# fruits[1]="orange"
# print(fruits)

# #update
# fruits[2]="aaaaaaaaa"

# #insert at the end
# fruits.append("pineapple")
# print(fruits)

# #insert at any position
# fruits.insert(2,"hello")
# print(fruits)

# #remove
# fruits.remove("apple")
# print(fruits)

#type1: parameter less and non retrun type function
def add():
    a=10
    b=20
    result=a+b
    print(result)
add()




#type2: with parameter and non return type function
def add(a,b):
    
    result=a+b
    print(result)

x=5
y=10
add(x,y)



#type3: with parameter and return type function
def add(a,b):

    result=a+b

    return result

final_result=add(5,6)
print(final_result)

#type4: parameter less and return type function
def add():
    a=6
    b=10
    result=a+b
    print(result)
    return result

final_result=add()
print(final_result)