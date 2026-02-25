# #datatype is a programming data we use for storting or manupulations
# #Classify the data in two types
# #1. based on data
# #  a.text b. numeric type c. sequence type d. mapping type e. set type f. boolean type g. binary type 
# #nemric ---> int,flot,complex
# #sequencee --> list,tuple,range
# #mapping -->dictionary
# #set --->sets and frozensets
# #boolen --->bool
# #binary ---> bytes,bytearay,memoryview

# #based on how they store
# #1.primitive --> int,flot,complex,bool,none,string.
# #2.non-primitive -->list,tuple,set,dictionary,functions,regex.

# # x=4
# # print(x)
# # print(id(x))
# # x=5
# #id() ---> it is a method used to return or show the idenity or address or memory location of a value

# # int --> it is a pure numeric data which have whole number only
# # # eg: user mobile number,age,pincode,quantity
# # # flot --> decimal number
# # # str--> group of charcters which enclose in b/w ""
# # bool ---> which contains the conditions like true/false


# #list -->[]
# #tuple -->()
# #sets -->{}
# #dictionary --> {key value}
# #functions -->def
# #regex --->r""
# #none-->none
# #date and time---> timezone

# students= ['harish','manohar','kiran','pooja','divya']
# # print(len(students))
# # print(students[2])
# # # [] ---> accessing the elemts 
# # print(students[len(students)-2])
# students[2]='Devar'
# print(students)##update the list with positive indexing 
# #append --> inserting new value
# # #two types of approach for using method
# # methodname(list_variable_name)
# # #here we are passing entie as a input
# # list_variable_name.method()
# # #we pass a new value as a input to be apply for the list
# students.append('sunny')
# print(students)

# #remove --> removes the list value 
# students.remove('sunny')
# print(students)

# # extend--> add more values to the list and it should be like list only [] in () should not be ()

# students.extend(['vijay','abr','sri'])
# print(students)

# #pop --> removes last element by default
# students.pop()
# print(students)
# students.pop(2)#removes the second indexed value i.e +ve or -ve values 
# print(students)

# cart =['shirts','facewash','bodyspray','shoes']
# print(cart)

#1.change bodyspray to perfume
#2.add watch to cart
#3.remove short fron the cart 
#4.find the cart size

# cart[2]='perfume'
# print(cart)
# cart.append('watch')
# print(cart)
# cart.remove('shoes')
# print(cart)
# print(len(cart))
# cart.append('Belt')
# print(cart)
# cart.remove('Belt')
# print(cart)

"""
[] for list
() for tuples
{} for set and dictonaries

list are mutable
stores the ordered indexed values
list are dynamic
lists are alower than tuples 

"""

# list1=[1,2,3,64,58,75]
# print(list1)

# list1[2]='hello' 
# print(list1)

# del list1[2]
# print(list1)

#Tuples
"""
immutable
to store the final data we wil use tuples
tuples excutes faster than list 
tuples can accepts duplicates and heterogenous data
we can access the values from tuples using indexing beacuse it will store values in ordered collection
tuple are only readable
"""
#CURD Operations

# tuple1=(1,2,3,5,'hello','Bye')
# print(tuple1)
#tuple1[2]='hellllooo' # can't be done because tuples can't be updated 

# tuple2=([1,2],3,4)
# print(tuple2)
# print(tuple2[0][1])
# tuple2[0][1]='hellooo'
# print(tuple2)

# tuple3=('hello','welcome','python','sql')
# # want to add 'excel' in the given tuple

# cnvrted_list=list(tuple3)
# print(cnvrted_list)

# cnvrted_list.append('excel')
# print(cnvrted_list)

# cnvrted_tuple3=tuple(cnvrted_list)
# print(cnvrted_tuple3)

# print(len(cnvrted_tuple3))

# del cnvrted_tuple3[2]   in tuples we can't delete once it is assigned 
# print(cnvrted_tuple3)


"""
sets are used to store the unique values as a unordered list
whwnever we try to print the sets it always gives random order only especially for sting values 


"""

# set1={1,2,3,4,5,6,2,6,2,3,1,}
# print(set1)

# num=20
# value1='hiii'
# print(hash(num))
# print(hash(value1))

# op=set1|{108} # union function which add values in the set 
# print(op)

# op1=op-{4} # - for removing from the set 
# print(op1) "" when i give op=set1-{4} it takes from the original set ""

#1. set to list
# set1={1,2,4,'hii','byee'}
# list1=list(set1)
# print(list1)

# #2. set to tuple
# set2={1,2,4,'hello','bro'}
# tuple1=tuple(set2)
# print(tuple1)

"""
dictionary is used to store a full information of a particular person,product,color..
it store the values in key-value pair
should not allow the duplicates
key always should be in a string only 
"""

# std_info={"name":"prabhas","gender":"male","age":29,"phone_number":8985956596}
# print(std_info)
# print(std_info['name'])
# print(std_info.get('name'))

# std_info["role"]="actor"
# print(std_info)

# del std_info["phone_number"]
# print(std_info)


# list0=['manohar','manoj','surya','kiran','john']
# print(list0)
# print(list0[0])
# print(list0[4])
# list0[2]='python_student'
# print(list0)
# del list0[1]
# print(list0)


# tuple0=('manoj','manohar',1,2,3)
# print(tuple0)
# # tuple0[1]='hellooo'
# # print(tuple0)
# cnvrted_list=list(tuple0)
# print(cnvrted_list)
# cnvrted_list.append('excel')
# print(cnvrted_list)
# cnvrted_tuple=tuple(cnvrted_list)
# print(cnvrted_tuple)

# set0={1,2,3,4,'hello','hiii'}
# print(set0)
# ip1=set0|{150}
# print(ip1)
# ip2=ip1-{4}
# print(ip2)





