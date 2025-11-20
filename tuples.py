#Immutable, ordered, support duplicate, indexing
t1=(1,"a",2,"b",3,4,5,5,5,6)
print(t1.count(5))  #tuple.count(value)

print(t1.index("a"))

# for i in range(len(t1)):
#     print(t1[i])

# for i in t1:
#     print(i)
i=0
while i<len(t1):
    print(t1[i])
    i+=1
