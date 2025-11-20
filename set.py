#heterogemouns, unordered, not support indexing, mutable, not support dulicates

s1={12,"a",13,1,4,15}
s1.add(11)
s1.remove(12)
s1.pop()#remove from random position
s2=s1.copy()
#s2.clear() #op: set()
s3={"a","b","c","d","e"}
print(s2.union(s3)) 
s3.update([1,2,3])# add multiple elements
print(s3)

s3.discard(3)#remove one element at a time
print(s3)
print(s3.intersection(s1))
s3.intersection_update(s1) #set1 will be updated 
print(s3)

