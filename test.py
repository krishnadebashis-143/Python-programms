# ##Ask for the user’s first name and display the output message 
# firstname=input("enter first name \n")
# print("firstname=",firstname)
#-------------------------------------------------------------------------------
##Ask for the user’s first name and then ask for their surname and display the output message
# firstname=input("enter first name \n")
# surname=input("enter the surname \n")
# print("final name = ",firstname,surname)
#-------------------------------------------------------------------------------
##Write code that will display the joke “What do you call a bear with no teeth?” and on the next line display the answer “A gummy bear!” Try tocreate 
#it using only one line of code. 
#print("What do you call a bear with no teeth? \n A gummy bear!")
#-------------------------------------------------------------------------------
# Ask the user to enter two numbers. Add them together and display the answer as The total is
# a=int(input('enter a integer'))
# b=int(input('enter a integer'))
# print("The total is = ",a+b)
#------------------------------------------------------------------------------
# a=int(input('enter a integer'))
# b=int(input('enter a integer'))
# c=int(input('enter a integer'))
# add=a+b
# mul=add*c
# print("answer = ",mul)
#------------------------------------------------------------------------------
# a=int(input('a = '))
# b=int(input('b = '))
# if a>=b:
#     print("a is larger")
# else:
#     print('b is larger')
#----------------------------------------------------------------------------------
# a= int(input('enter a number '))
# if a>=20:
#     print("Too high")
# else:
#     print("Thank you")
#----------------------------------------------------------------------------------------
# a= int(input('enter a number '))
# if a<=20 and a>=10 :
#     print("Thank you")
# else:
#     print("incorrect")
#-------------------------------------------------------------------------------
# colour= input("enter your favourite colour ")
# if colour=="red" or colour=="RED" or colour=="Red":
#     print("I like red too")
# else:
#     print("i dont like that colour , i prefered red")
#-----------------------------------------------------------------------------
# raining= input("it is raining  ")
# raining= str.lower(raining)
# if raining=="yes":
#     windy=input("it is windy ")
#     windy= str.lower(windy)
#     if windy=="yes":
#         print("It is too windy for an umbrella")
#     else:
#         print("Take an umbrella")
# else:
#     print("enjoy your day")  
#------------------------------------------------------------------------------------
# age=int(input("enter your age "))
# if age>=18 :
#     print("You can vote")
# elif age==17:
#     print("You can learn to drive")
# elif age==16:
#     print("You can buy a lottery ticket")
# else :
#     print("You can go Trick or Treating")   
#-----------------------------------------------------------------------------------
# user=int(input("enter a number among 1,2 or 3 = "))
# if user==1:
#     print("Thank you")
# elif user==2:
#     print("Well done")
# elif user==3:
#     print("correct")
# else:
#     print("Error message")
#---------------------------------------------------------------------------
# user=input("enter your first name ")
# length=len(user)
# print(length)
#-------------------------------------------------------/
# fn=input("enter your first name ")
# ln=input("enter your last name ")
# fullname=fn+" "+ln
# length=len(fullname)
# print(fullname)
# print(length)
#-------------------------------------------------------------
# firstname=input("enter your firstname ")
# surname=input("enter your surname ")
# firstname=firstname.title()##title() used for doing capital letter beginning of a word
# surname=surname.title()
# fullname=firstname + " " + surname
# print(fullname)
#-----------------------------------------------------------------------
# user=input("enter first line of a nursery rhyme ")
# length=len(user)
# print("length of the line is = ",length)
# start=int(input("enter starting number "))
# end=int(input("enter ending number "))
# part = (user[start : end])
# print(part)
#-----------------------------------------------------------------------
# word=input("enter a Word ")
# word=word.upper()
# print(word)
#-------------------------------------------------------
# user=input("enter your firstname ")
# if len(user)<5:
#     user2=input("enter your surname")
#     user=user+user2
#     print(user.upper())
# else:
#     print(user.lower())
#------------------------------------------------------------------
# user=input("enter a word ")
# first=user[0]
# length=len(user)
# rest=user[1:length]
# if first != "a" and first != "e" and first != "i" and first != "o" and first != "u" :
#     newword = rest + first + "ay"
# else:
#     newword = user+"way"
# print(newword.lower())
#-------------------------------------------------------------------------
# user=float(input("enter a number "))
# answer = user*2
# print(answer)
# print(round(answer,2))
#------------------------------------------------------------------
# import math
# print(round(math.pi,15))
#-------------------------------------------------------
# user=input("enter your name ")
# for i in range (0,3):
#     print(user)
#-----------------------------------------------------------
# name=input("enter your name")
# number= int (input("enter a number"))
# for i in range(0,number):
#     print(name)
#-------------------------------------------------------------
# name=input("enter your name ")
# for i in name:
#     print(i)
#-------------------------------------------------------------
# name=input("enter your name ")
# number=int(input("enter a number "))
# for x in range(0,number):
#     for i in name:
#         print(i)
#-----------------------------------------------------------
# num=input("enter a number between 1 and 12 ")
# for i in range (0,13):
#     answer=i*num
#     print(i,"x",num,"=",answer)
#----------------------------------------------------------------


# import calendar
# print(calendar.calendar(2024))
# def is_leap_year(year):
#     return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# def get_days_in_month(month, year):
#     days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#     if month == 2 and is_leap_year(year):
#         return 29
#     return days_in_month[month - 1]

# def get_start_day_of_year(year):
#     # Using Zeller's Congruence to find the day of the week for January 1st of the given year
#     q = 1  # Day of the month
#     m = 11  # March is treated as January (shift of 2 months, so January becomes March)
#     K = (year - 1) % 100
#     J = (year - 1) // 100
#     h = (q + (13*(m + 1)) // 5 + K + K//4 + J//4 + 5*J) % 7
#     return (h + 5) % 7  # to convert to 0=Sunday, 1=Monday, ..., 6=Saturday

# def print_month(month, year, start_day):
#     print("Mo Tu We Th Fr Sa Su")
#     days_in_month = get_days_in_month(month, year)
#     current_day = 1
    
#     for i in range(start_day):
#         print("   ", end="")  # Print empty spaces until the first day

#     while current_day <= days_in_month:
#         print(f"{current_day:2d} ", end="")
#         start_day += 1
#         if start_day == 7:
#             start_day = 0
#             print()  # New line after Sunday
#         current_day += 1
#     if start_day != 0:
#         print()  # New line at the end of the month
    
#     return start_day  # Return the starting day for the next month

# def print_calendar(year):
#     months = [
#         "January", "February", "March", "April", "May", "June", 
#         "July", "August", "September", "October", "November", "December"
#     ]
    
#     start_day = get_start_day_of_year(year)
    
#     for i in range(12):
#         print(f"{months[i]} {year}".center(20))
#         start_day = print_month(i + 1, year, start_day)
#         print()

# # Print the calendar for 2024
# print_calendar(2024)


