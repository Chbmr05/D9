#normal statments and conditional statemenst 
#satatemenst which excute without depending on any conditiion are said to normal statements 
#statements which excute based on the conditions are said to conditional statements 

"""
1. Simple if --> if condition :
                     print()
2. If-else
3. If-elif-else
4. nested-if

"""

#Simple if 

# print("i'm a normal student")
# print("i'm a normal student2")
# if True:
#     print("i'm a conditional statements")
# # decisiion is deoends in expression (hardcoded)
# if 2==2:
#     print("i'm a conditional statments2")

# if ' ':
#     print("hello world")
# print("welcom")

# if False:
#     print("true statment")
# else:
#     print("false statment")


# profile= "private"
# if profile == "public":
#     print("Profile is Public")
# else:
#     print("Profile is not Public")


# profile= input("enter public or private:")
# if profile == "public":
#     print("Profile is Public")
# else:
#     print("Profile is not Public")


# profile= input("enter public or private: ")
# if profile == "public":
#     print("Profile is Public")
# elif profile == "private":
#     print("Profile is not Public")
# else:
#     print("Incorrect Status")


# if candidate is selected send offer letter , if rejected send rejection mail, if in hold send a mail that is on hold

# Candidate = input("Enter the Status: ")
# if Candidate =="Selected":
#     print("The candidate is selected")
# elif Candidate  =="Hold":
#     print("The Satus is on Hold")
# elif Candidate =="Rejected":
#     print("The candidate id rejected")
# else:
#     print("Go and try for jobs")

# if a students knows python sql and powerbi

# Candidate=input("Enter your skills: ")
# if Candidate == "python":
#     print("Become a Python Developer")
# elif Candidate =="sql":
#     print("Become a sql developer")
# elif Candidate =="python sql":
#     print("Candidate know basics about programming lanuage")
# elif Candidate == "python sql excel powerbi":
#     print("You can becoma a data analyst")
# else:
#     print("Join 10K coders")


#nested if ---> if we want to add conditions inside the other conditions (either if they are true or false)
#we can use multiple if's inside a if or else

"""
if condition:
    if condition 1.1:
           print("statement1")
else:
    if condition 1.2:
                print("statment2")
    
--------------------------------------------------

if condition:
    if condition 1.1:
           print("statement1")
    else:
                print("statments2")
elif condition 2:
    if condition 1.2:
                print("statment3")
    else:
                print("statments4")
else:
    print("statement5")
"""


#if account is private -->if both are friends--->can send message
#if account if public-->send msg direcctly
# if account is  private --->both are not frnds-->u can't send message

# account=input("Enter your account status: ")
# frinds=input("Both are frnds or not: ")
# if account == "private":
#     if frinds =="yes":
#         print("Can send msg direcctly")
#     else:
#         print("Can't send msg directly")
# elif account == "public":
#     if frinds =="no":
#         print("Can send msg directly")
#     else:
#         print("You aren't frnds")
# else:
#     print("become frnds")

# is_account_private=False
# are_friends=False
# allow_everyone=False


# if are_friends:
#     print("send msg directly")
# else:
#     if is_account_private:
#         print("they can not send msg")
#     else:
#         if allow_everyone:
#             print("everyone can send msg")
#         else:
#             print("only frnds can send msg directly until their accept")


#if purchase amount is greter than or equal to 500/- then delivery will be free
#if not then the delivery charges we charged 50/- by default
#purchase amount shouold be calcluted based on the item and quatity
#if distance is more than 3kmm then we need to 10/- extraa for delivery 

# price=int(input("Enter iteam price: "))
# quatity=int(input("Enter the iteam quatity: "))
# purchase=quatity * price
# distance=int(input("Enter the Distance: "))

# if distance<=3 and purchase>=500:
#     print("No extra charge for the delivry")
# else:
#     if purchase <500:
#         if distance<=3:
#             print("Extra 50/- will be added to bill as a delivery charge")
#         elif distance>3:
#             extra_distance=distance-3
#             total_deliveryfee=extra_distance*10+50
#             print(f"amount of {total_deliveryfee} will be added to the bill")
#     else:
#         print("No delivery charges")

# if  purchase>=500:
#     print("No extra charge for the delivry")
# else:
#     if distance<=3:
#             print("Extra 50/- will be added to bill as a delivery charge")
#     else:
#             print(f"amount of {(distance-3)*10+50} will be added to the bill")



"""
credir card management

spend the money if we have enough limit
pay the bill as per the due amount
"""

#limit _available
#spending amount --> checks the limit and spend the amount
# once u spend the amount --> then limit should br reduced and the due amount should be increses
# pay the bill-->
# limit should be increase and then due  should be reduce

# limit_available=int(input("Enter your limit: "))
# spending_amount=int(input("Enter your spending amount: "))
# due_amount=0
# if limit_available<=spending_amount:
#       limit_available -=spending_amount
#       due_amount +=spending_amount
#       print("You can spend")
# elif spending_amount<=due_amount:
#     limit_available += spending_amount
#     due_amount -= spending_amount
#     print("you can pay")
# else:
#      print("Invail statements")

limit=int(input("Enter your limit: "))
print("""
choose 1 fro spending card,
choose 2 fro paying the bill
""")
choice=int(input("Enter your choice: "))
due=0
if choice == 1:
    spending_amount = int(input("Enter "))


















