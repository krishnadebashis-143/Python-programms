s="krishna debashis"
print(s.upper())
print(s.lower())
print(s.swapcase()) #convert upper letters to lower and vice-versa
print(s.capitalize())#capitalize only first letter
print(s.title())#capitalize every words 1st leter
print(s.casefold())#Converts a string to lowercase also handles special characters .
print(s.count("s"))
print(s.index("r"))
print(s.rindex("a"))#find highest index of a
print(s.find("k"))#find where letter is present
print(s.rfind("a"))
print(s.split("a",2))#where a is present separate there only
print(s.splitlines())#make string --> [" string"]
print(s.partition("a"))#('krishn', 'a', ' debashis')
s="**krishna**"
print(s.strip("*"))#remove characters, spaces
