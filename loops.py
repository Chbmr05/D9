#whenever we need to implemeent as per the dataset we can consider the size of the data 

# list=["tank1","tank2","tank3","tank4"]

# #task is to fill the tank

# for x in list:
#     print(f"Filling the water in {x}")



# students=["manohar","yaswanth","mineesh","karthik","lokesh"]

# for student in students:
#     print(student)


# students=["manohar","yaswanth","mineesh","karthik","lokesh"]
# count=0
# for student in students:
#     count+=1
#     print(f"{student} index is {count-1}")


# list=[1,2,3,4,5,6,7,8,9,10]

# for num in list:
#     print(f"7x {num}={num*7}")


#list of reels informaation based on few catogires 
#movies,travel,tech,food,cringe wiwth reelid,likescount,category
#need to add new propeety status with super vial and viral and general as per the conditions
#if likes >=20k then super viral
#if likes >=10k then viral
#if likes <=10k then genral

# reels = [
#     {"reelid": 101, "likescount": 25000, "category": "movies"},
#     {"reelid": 102, "likescount": 18000, "category": "travel"},
#     {"reelid": 103, "likescount": 32000, "category": "tech"},
#     {"reelid": 104, "likescount": 40000, "category": "food"},
#     {"reelid": 105, "likescount": 12000, "category": "cringe"},

#     {"reelid": 106, "likescount": 27000, "category": "movies"},
#     {"reelid": 107, "likescount": 35000, "category": "travel"},
#     {"reelid": 108, "likescount": 29000, "category": "tech"},
#     {"reelid": 109, "likescount": 41000, "category": "food"},
#     {"reelid": 110, "likescount": 9000,  "category": "cringe"}
# ]
# for reel in reels:
#     if reel ["likescount"]>=20000:
#         reel["Satuts"]="super_viral"
#     elif reel ["likescount"]>=10000:
#         reel["satus"]="Viral"
#     else:
#         reel["Status"]="General"
# for reel in reels:
#     print(reel)


# num=int(input("enter your number: "))
# for x in range (1,11):
#     print(f"{num} x {x} ={num *x}")


# if num is divisible by 2 then print num -fizz
# if num is divisible by 5 then print num -buzz
# if num is divisible by 2 and 5 then print num -fizz-buzz

# for num in range (1,10):
#     if num%2 == 0:
#         print(num,"Num is Fizz")
#     elif num%5 == 0:
#         print(num,"Num is Buzz")
#     elif num%2 == 0 and num%5 == 0:
#         print(num,"Num is Fizz & Buzz")
#     else:
#         print("Normal")

# for i in range (11):
#     print(i)

# Printing even number 

# for i in range (22):
#     if i%2 == 0:
#         print(i)

# Printing odd numbers 

# for i in range (20):
#     if i%2 !=0:
#         print(i)

# Sum of total

# OP=0

# for i in range (20):
#     OP+=i
#     print(OP)

# count the no didgits that are divible by 3 between 1-30

# count =0

# for i in range (1,30):
#     if i%3 == 0:
#         count+=i

# print(count)


# count=1
# for i in range (30):
#     if i%5 == 0:
#       count+=i

# print(count)

# Reversing a number

# for i in range (10,0,-1):
#     print(i)

# Str Count

# text = "Programming"
# count=0

# for ytho in text :
#     if ytho in 'aeiou':
#         count+=1

# print(count)







#While Loop

# i=5
# while i<=20:
#     print(i)
#     i+=1

# i=1
# while i<=50:
#     print(i)
#     i+=1

# i=50
# while i>=1:
#     print(i)
#     i-=1


# op="Manohar"
# i=len(op)-1

# while i>=0:
#     print(op[1])
#     i-=1


#strong Number
#perfect number
#perfect square
#neon
#sunny
#buzz

#1. Sum of digits in given number 
# Prints digits in reverse from given num 

# num=1254
# while num>0:
#     id=num%10
#     print(id)
#     num=num//10


#count the digits in given num

# count=0
# while num>=1:
#     id=num%10
#     print(id)
#     count+=1
#     num=num//10

# print(count)


# Sum of gdigits in given num
#125--->8
#246--->12

num=125

# while num>0:
#     id=num%10
#     print(id)
#     num=num//10

# count=0
# while num>=1:
#     id=num%10
#     print(id)
#     count+=id
#     num=num//10

# print(count)

# OR

# sum=0
# while num>=1:
#     id=num%10
#     sum+=10
#     num=num//10

# print(sum)

# sum of square of given number

# sum=0
# while num>=1:
#     id=num%10
#     sum+=id**2
#     num=num//10
# print(sum)


# num=123
# rev=0
# while num>=1:
#     id=num%10
#     rev=rev*10+id
#     num=num//10

# print(rev)


# num=0
# while num<10:
#         num+=1
#         print(num)



# num=10
# while num>0:
#     num-=1
#     print(num)

x=123321
a=x.count(1)
b=x.count(2)
c=x.aount(3)
y={1:{a},2:{b},3:{c}}
print(y)











