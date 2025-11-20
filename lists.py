#mutable, ordered, support duplicate, indexing
list=[1,2,3,4]
print(len(list))
# print(list.clear())
# list.append(5)
list.extend([12,13,14]) #add at last without braces
list.reverse()
list.sort()
# list1=list.count(1)
# print(list1)
list2=list.copy()
print(list2)
list.insert(1,1000) #(index,input)
list.pop(2) #index require
list.remove(1000) #value require
ls=list.index(1) #checking index of any value
print(ls) 

l1=[1,"s",2,3,4]
l2=[5,6,7,8]
print(l1+l2) #cocatenation

