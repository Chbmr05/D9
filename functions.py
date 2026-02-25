# # the main purpose of the function is to reduce the length of the code

# """
# A dunction is a reusable block of the code or statements that performs a specfic task 
# it helps organize code and avoide repetations unneccsessary 
# by default the function will returns None if it is not returing anything specifically 

# """

# # def is the keyword
# # static function : unction which gives always same output without taking any input

# def sample ():
#     print("Hello sample")

# sample() # Calling the function

# # Dynamic unction: unctions which gives different output based on given inputs 

# """
# while building dynamic function yoou should take inputs in form off parameter/arguments while using functions

# eg: def sampe (name,city):
# print(name,city)

# sample ('kiran','hyd')
# sample ('manohar','bza')


#  here name and city are parameters and kiran adn hyd are the arguments

#  count off parameters and arguments should be equal always
#  always postions o parameters and arguments should be matched 
#  innterpreter will go to function cell intially then enter the inside the function arguments with the arguments 
#  in dynamic unctions we have two types based on how we are passsing arguments 
#  1.positional argumnets
#  2. default parameters --> when we have deffault values which should not be changed inside the funcion than we can use df


# """

# def sample (name,city):
#     print(name,city)

# sample ('kiran','hyd')
# sample ('manohar','bza')


# # deffault parameters

# def function1 (y,z,x=25):
#     print(x,y,z)

# function1(4,5)

# # default parameter can be overwrite if you pass value though arguments 

# def function2 (y,z,x=25):
#     print(x,y,z)

# function2(4,5,20)

# # Arbitory arguments 

# """
# whenever we don't know the counto farguments  to be  pass we need to use the this arbitory arguents by usind (*p)
# """








# # key word arbitory arguments 

# """
# whenever we don't the specify order o argumenst to be followed rthen we wil pass arguments with variable names then those arguments can be assigned to 
# single paramenter in the form the dictory .
# """

# # def ramayana(first,second,third):
# #     print(f"first one is {first},second one is {second},third one is {third}")


# # ramayana(third='bharath',first='rama',second='lashman')


# # when ever we dont know count of arguments---> *parameter/argum
# # when ever we dont know count/order---> **argmts/parameter


# Write a Python function that takes three numbers as arguments and returns the largest of them.

# def sum1 ():
#     list1=[1,2,3,5,8,78,6985,7154,3258963,458742666]
#     return (max(list1))

# print(sum1())
    

# Create a function that takes a list of numbers and returns the sum of all elements in the list.

# def sum2():
#     list2=[1,2,3,4,5]
#     return (sum(list2))

# print(sum2())

# Write a function that accepts a number and a range (e.g., min and max) and returns True if the number is within the range, and False otherwise.

def sum3():
    num = 2
    if num in range(1,20):
        print(True)
    else:
        print(False)
    
sum3()


# Write a function that accepts a string and counts the number of uppercase and lowercase letters within it.





















