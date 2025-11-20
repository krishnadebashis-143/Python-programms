#1
# for i in range(1,11):
#     print(i)

#2
# n=int(input("Enter a range:"))
# sum=0
# for i in range(1,n+1):
#     sum +=i
#     print(sum)

#3
# num=int(input("enter a number: "))
# for i in range(1,11):
#     print(f"{num} x {i}={num * i}")

#4
# num=int(input("enter a number: "))
# if num%2==0:
#     print("even")
# else:
#     print("odd")

#5
# num=int(input("enter a number: "))
# fact=1
# for i in range(1,num+1):
#     fact *= i
# print(fact)

#6
# for i in range(1,50):
#     if i%2==0:
#         print(i)

#7(Reversing a number)
# num=int(input("enter the number: "))
# rev=0
# while num>0:
#     rev=rev*10+num%10
#     num //= 10
# print(rev)

#Using Inbuilt function
# num=str(int(input("enter a number: ")))
# num1=int(''.join(reversed(num)))
# print(num1)

#8 check pallindrome
# num=int(input("enter the number: "))
# temp=num
# rev=0
# while num>0:
#     rev=rev*10+num%10
#     num //= 10
# if(rev==temp):
#     print("Number is palindrome")
# else:
#     print("not pallindrome")

#9
# a=1
# b=2
# c=3
# if a>b and a>c:
#     print("a is larger")
# elif b>a and b>c:
#     print("b is larger")
# else:
#     print("c is larger")

#10
# a=int(input("Enter a number "))
# b=(int(input("Enter a number ")))
# print(f"a={a},b={b}")
# a,b=b,a
# print(f"b={b},a={a}")

#11 count vowels
# name=input("enter your name: ").lower()
# count=0
# for i in name:
#     if i in 'aeiou':
#         count +=1
# print(count)

#12 reverse a string
# name=input("enter your name: ")
# rev=''
# for i in name:
#     rev=i+rev
# print(rev)

#13
# num=int(input("enter a range: "))
# list1=[]
# for i in range(1,num+1):
#     list1.append(i)
# print(max(list1))
# print(min(list1))

# list1=list(map(int,input("enter numbers: ").split()))
# print(max(list1))
# print(min(list1))

#14
# s=input("enter any string: ")
# rev=s[::-1]
# if rev==s:
#     print("its palindrome")

#15
# s=input("enter a sentence: ")
# words=s.split()
# print(len(words))

#16 remove duplicates
# num=list(map(int,input("enter numbers: ").split()))
# new_list=list(set(num))
# print(new_list)

# num=list(map(int,input("enter numbers: ").split()))
# new_list=[]
# for i in num:
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)

#17 sorting a list
# num=list(map(int,input("enter numbers: ").split()))
# for i in range(len(num)):
#     for j in range(i+1,len(num)):
#         if num[i]>num[j]:
#             num[i],num[j]=num[j],num[i]
# print(num)

#18 sum of all elements
# num=list(map(int,input("enter numbers: ").split()))
# sum=0
# for i in num:
#     sum +=i
# print(sum)

#19 star pattern
# n=int(input("enter a number: "))
# for i in range(1,n+1):
#     print("*"*i)

#20 fibonacci
# n=int(input("enter a number: "))
# a,b=0,1
# for i in range(1,n+1):
#     print(a,end=" ")
#     a,b=b,a+b


#list comprehension
# x,y,z,n=map(int,input("enter numbers: ").split())
# result=[[i,j,k]for i in range(x+1)
#                for j in range(y+1)
#                for k in range(z+1)
#                if(i+j+k)!=n]
# print(result)

#Runner up score
# list1=list(set(list(map(int,input("enetr numbers: ").split()))))
# list1.sort()
# print(list1[-2])

#Given names and scores of students, print the names of students with
# the second-lowest score, in alphabetical order.
# students=[]
# n= int(input("enter the range: "))
# for i in range(n):
#     name=input("enter the name: ")
#     scores=float(input("enter the name: "))
#     students.append([name,scores])
# second_lowest=sorted(list(set([s[1] for s in students])))[1]
# names=sorted([s[0] for s in students if s[1]==second_lowest])

# for name in names:
#     print(name)

#Given a dictionary of students with marks, print the average marks for a given name

# n=int(input("enter numbers: "))
# student_marks={}
# for i in range(n):
#     data=input().split()
#     name=data[0]
#     scores=list(map(float,data[1:]))
#     student_marks[name]=scores
# query=input()
# avg=sum(student_marks[query])/len(student_marks[query])
# print(avg)


# list1=list(set(list(map(int,input("enter numbers: ").split()))))
# list1.sort()
# print(list1[-2])

# class Solution:
#     def largestElement(self, nums):
#         nums1=list(set(nums))
#         nums1.sort()
#         return nums1[-1]

# nums=[1,2,2,4,6,5]
# obj=Solution()
# print(obj.largestElement(nums))


# def sorted(nums):
#     for i in range(len(nums)-1):
#         if nums[i]>nums[i+1]:
#             return "un sorted"
#     return "sorted"
# lists=[1,2,3,4,5,6]
# print(sorted(lists))

# lst=[1,2,3,4,5,6]
# target=9
# for i in range(len(lst)):
#     for j in range(i+1,len(lst)):
#         sum=lst[i]+lst[j]
#         if sum==target:
#             print(i+1,j+1)

# lst=[1,2,3,4,5,3]
# seen={}
# new_lst=[]
# for x in lst:
#     if x not in seen:
#         seen[x]=True
#         new_lst.append(x)
# print(new_lst)

# lst=[1,2,3,54,6]
# largest=float("-inf")
# second=float("-inf")

# for i in lst:
#     if i>largest:
#         second=largest
#         largest=i
#     elif i>second & i != largest:
#         second=i
# print(second)

#remove zeros to end
# nums=[1,2,3,0,4,5,0,2,5,0]
# num2=[]
# num3=[]
# n=len(nums)
# for i in range(0,n):
#     if nums[i]!=0:
#         num2.append(nums[i])
# for i in range(0,n):
#     if nums[i] ==0:
#         num3.append(nums[i])
# nums=num2+num3
# print(nums)
nums=[1,2,3,0,4,0,0,2,5,0]
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]==0:
            nums[i],nums[j]=nums[j],nums[i]
print(nums)