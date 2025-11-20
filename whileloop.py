# total=0
# while total<50:
#     num = int(input("enter a number "))
#     total = num + total
# print("the total is ",total)
#...........................................
# num=0
# while num<5:
#     num=int(input("entr a number"))
#     print("the last number you entered was a", num)
#......................................................
# num1=int(input("enter a number "))
# total=num1
# again='y'
# while again=='y':
#     num2=int(input("enter a number "))
#     total=total+num2
#     again = input("do you want to add any number enter Y/N ")
# print("the total is ",total)
#....................................................................
# again='y'
# count=0
# while again=='y':
#     name=input("enter a name you wants to invite to a party ")
#     print(name,"has now been invited")
#     count=count+1
#     again= input("do you want to invite somebody else ")
# print("you have ",count,"people coming to your party")
#..............................................................................
# s=input()
# x=s.count("#")
# s=s.replace("#","")
# print("#"*x+s)
# ---------------------------------------
# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n-1)

# number = 5
# print(factorial(number))  # Output: 120
# import string

# def contains_all_alphabets(s):
#     alphabet = set(string.ascii_lowercase)
#     return set(s.lower()) >= alphabet

# test_string = "Krishna Debashis Nayak"
# print(contains_all_alphabets(test_string))  # Output: True

# import string

# def is_pangram(s):
#     # Convert the string to lowercase to ensure case insensitivity
#     s = s.lower()
    
#     # Create a set of all the lowercase alphabet letters
#     alphabet_set = set(string.ascii_lowercase)
    
#     # Create a set of all characters in the input string
#     input_set = set(s)
    
#     # Check if all alphabet letters are in the input string set
#     return alphabet_set.issubset(input_set)

# # Example usage
# input_string = "The quick brown fox jumps over the lazy dog"
# print(is_pangram(input_string))  # Output: True


# def fibonacci(n):
#     series = [0, 1]
#     while len(series) < n:
#         series.append(series[-1] + series[-2])
#     return series

# number = 10
# print(fibonacci(number)) 
# def first_non_repeated(s):
#     char_count = {}
#     for char in s:
#         if char in char_count:
#             char_count[char] += 1
#         else:
#             char_count[char] = 1
#     for char in s:
#         if char_count[char] == 1:
#             return char
#     return None

# string = "swiss"
# print(first_non_repeated(string))  # Output: 'w'

def fibonacci(n):
    series = [0, 1]
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series

number = 10
print(fibonacci(number))