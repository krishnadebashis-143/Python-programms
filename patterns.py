#Right anlged triangle
# n=4
# for i in range(1,n+1):
#     print("*"*i)

#Inverted triangle
# n=4
# for i in range(n,0,-1):
#     print("*"*i)

#Pyramid
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i) +"* "*i )

#Inverted pyramid
# n=5
# for i in range(n,0,-1):
#     print(" "*(n-i) + "* "*i)

#Right angle number pattern
# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

#Inverted number triangle
# n=5
# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

#Floyd triangle         
'''
1
2 3
4 5 6
7 8 9 10
'''
n=4
num = 1
for i in range(1, n+1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
'''
Accept both heterogeneous (mixed types) and homogeneous values.
Accept key-value pairs, for n number of values.
Display the sum of all numeric values (heterogeneous sum).
Display only key-value pairs where values are integers.
'''
def process_dict(**kwargs):
    total_sum = 0
    int_dict = {}

    for key, value in kwargs.items():
        # Sum numeric values (int or float)
        if isinstance(value, (int, float)):
            total_sum += value
            # Keep only integers in int_dict
            if isinstance(value, int):
                int_dict[key] = value

    print("Sum of numeric values:", total_sum)
    print("Key-value pairs with integer values only:", int_dict)


# Example usage
process_dict(a=10, b=5.5, c="hello", d=20, e="world", f=15)


