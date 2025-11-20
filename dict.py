#homo and hetero, not support indexing, support duplicate values not keys,mutable
d={"fruit":"apple","price":100, "color":"black", "type":"fresh"}
d.update({"number":3})
print(d)
print(d.setdefault("number")) #require key for getting value
d.pop("number") #require key 
print(d)
print(d.get("fruit")) #require key
d.popitem() #poped any item
print(d)

keys=d.fromkeys(d)#getting Keys:None
print(keys)

print(d.keys())#getting only keys dict_keys([key1,key2,key3])
print(d.values())#getting only values dict_values([val1,val2.val3])
print(d.items())#getting items dict_items([(item1),(item2),(item3)])

