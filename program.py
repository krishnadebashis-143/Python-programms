#Ask for the user’s first name and display the output message
# firstname=input("Enter your name")
# print(firstname)

#Ask for the user’s first name and then ask for their surname and display the output message
# firstname=input("Enter your name")
# lastname= input("enter your last name")
# print(firstname + lastname)

#Write code that will display the joke “What do you call a bear with no teeth?” and on the next line display the answer “A gummy bear!” Try to create it using only one line of code. 
#print("What do you call a bear with noteeth?\nAgummy bear")

# num1=int(input("enter a number1 : "))
# num2=int(input("enter 2nd number : "))
# num3=int(input("enter 3rd number : "))
# add=num1+num2
# answer=add*num3
# print(answer)

# pizza_slices=int(input("enter the slices of pizza you have started : "))
# pizza_eaten=int(input("Enter how many piece you have eaten : "))
# slices_left=pizza_slices-pizza_eaten
# print(slices_left )

# Name=input("enter your Name : ")
# age=int(input("enter your age : "))+1
# print(Name, " next birthday you will be ", age)

# price=int(input("Enter the total bill : "))
# dinner=int(input("how many dinners there are : "))
# each_pay=price/dinner
# print("each person must pay : ",each_pay)

# num_days = int(input("enter the number of days : "))
# hours = num_days*24
# minutes=hours*60
# seconds=minutes*60
# print("total hours : ",hours,"minutes : ",minutes,"seconds : ",seconds)

# weight=int(input("Enter your weight : "))
# print("your weight in pounds : ",weight*2204)

# num1=int(input("enter number over 100 : "))
# num2=int(input("enter the number under 10 : "))
# times=num1/num2
# print(num1," is ",times," times greaterthan from ",num2)

# num1=int(input("enter number : "))
# num2=int(input("enter the number : "))
# if num1>num2:
#     print("num2 ",num2)
#     print("num1 ",num1)
# else:
#     print("num1 ",num1)
#     print("num2 ",num2)

# num1=int(input("enter number : "))
# if num1>=20:
#     print("too high ")
# else:
#     print("Thank you ")

# num1=int(input("enter number between 10 to 20 : "))
# if num1>=10 and num1<=20:
#     print("thank you")
# else:
#     print("incorrect answer")

# color=input("enter your color : ")
# if color in("red","Red","RED"):
#     print("I like red too")
# else:
#     print(f"idon't like {color} I prefer red")

# answer=input("Is it raining : ").lower()
# if answer=="yes":
#     windy=input("is it windy : ").lower()
#     if windy=="yes":
#         print("It is too windy for an umbrella")
#     else:
#         print("Take an umbrella ")
# else:
#     print("enjoy your day ")

# age = int(input("enter your age: "))
# if age >=18:
#     print("you can vote ")
# elif age==17:
#     print("You can learn to drive")
# elif age==16:
#     print("You can buy a lottery ticket ")
# elif age<16:
#     print("Ypu can go Trickor treating")

# num=int(input("enter number : "))
# if num<10:
#     print("too low")
# elif num>10 and num<20:
#     print("Correct")
# else:
#     print("too high")

# num1=int(input("enter number between 1,2 or 3 : "))
# if num1==1:
#     print("Thank you")
# elif num1 ==2:
#     print("well done")
# elif num1 ==3:
#     print("Correct")
# else:
#     print("error message")

# name= input("enter your name : ")
# print("length of your name ",len(name))

# first_name= input("enter your first name : ")
# sur_name= input("enter your sur name : ")
# full_name=first_name+" "+sur_name
# print("Your full name is ",full_name, "and length is ",len(full_name))

# rhyme=input("enter your 1st line of rhyme : ")
# print("length of the rhyme : ",len(rhyme))
# start_num=int(input("enter a strating number : "))
# end_num=int(input("enter a ending number : "))
# print("cut section of your rhyme : ",rhyme[start_num:end_num])

# first_name= input("enter your first name : ")
# if len(first_name)<5:
#     sur_name= input("enter your sur name : ")
#     full_name=first_name+" "+sur_name
#     print(full_name.upper())
# else:
#     print(first_name.lower())

# name=input("enter your name : ").lower()
# if name[0] not in'aeiou':
#     new_name=name[1:len(name)]+name[0]+"ay"   
# else:
#     new_name=name+"way"
# print(new_name)


# name= input("enter your name: ")
# for i in range(3):
#     print(name)

# name =input("enter your name: ")
# n=int(input("give the number your number will be print: "))
# for i  in range(n):
#     print(name)

# name=input("enter your name: ")
# n=int(input("enter your number: "))
# print((name + "\n") *n)

# name=input("enter your namer: ") to print every characters of a name
# for i in name:
#     print(i)

# number=int(input("enter your number: "))
# name=input("enter your name: ")
# for x in range(number):
#     for i in name:
#         print(i)

# number=int(input("your number: "))
# if number>1 and number<12:
#     for i in range(1,11):
#         print(number*i)

# number=int(input("enter your number: "))
# if number<50:
#     for i in range(50,number-1,-1):
#         print(i)

# name=input("user enter your name : ")
# num=int(input("enter a number: "))
# if num<10:
#     print(name)
# else:
#     for i in range(3):
#         print("too high")

# total=0
# for i in range(3):
#     number=int(input("enter your number: "))
#     include=input("do you want to add this number with total: ")
#     if include=="yes":
#         total+=number
#         #print(total)
#     else:
#         pass
# print(total)

# direction=input("give your direction: ")
# if direction=="up":
#     number=int(input("enter a number: "))
#     for i in range(1,number+1):
#         print(i)
# elif direction == "down":
#     number=int(input("enter a number: "))
#     if number<20:
#         for i in range(20,number-1,-1):
#             print(i)

# ask=int(input("How many you wants to invite: ")) 
# if ask<10:
#     for i in range(ask):
#         name=input("enter the name: ")
#         print(f"{name } has been invited ")
# else:
#     print("too many people")


# total=0
# while total <=50 :
#     ask=int(input("enter a number: "))
#     total += ask
#     print(f"the total is: {total}")

# num=0
# while num<=5:
#     num=int(input("enter a number: "))
# print(f"the last number you have entered: {num}")

# num1=int(input("enter 1st number: "))
# num2=int(input("enter 2nd number: "))
# sum=num1+num2
# print(sum)
# while True:
#     user=input("do you want to add another number: ")
#     if user=="yes":
#         ask=int(input("Enter another number: "))
#         sum +=ask
#         print("The current sum is: ", sum)

# This part is optional
    # elif user=="no":
    #     print("The final sum is: ",sum)
    #     break
    # else:
    #     print("please enter yes or no: ")

# count=0
# while True:
#     guest=input("This man is also invited for this party: ")
#     print(f"{guest} has now been invited")
#     count +=1 
#     ask = input("do you want to add another person y/n: ")
#     if ask!="y":
#         print(count)
#         break










    

