# Tuple creation (without parentheses)
Programming_languages = "Pyhon", "Java", "C++", "C#"
print(type(Programming_languages))
print(len(Programming_languages))

# # Looping through the tuple
# for language in Programming_languages:
#     print(language)

# # Tuple creation (with parentheses)
# pramming_languages = ("Pyhon", "Java", "C++", "C#")
# print(type(Programming_languages))

# for language in Programming_languages:
#     print(language)

# # Tuple packing
# t = 12345, 54321, 'hello!'
# print(t)

# # Accessing element
# print(t[0])

# # Tuple Unpacking
# x, y, z = t  # Each element goes into separate variable
# print(x, y, z)

# # Nested tuples
# u = t, (1, 2, 3, 4, 5)
# print(u)

# # Access nested item
# print(u[1][3])

# # Tuples are immutable
# # t[0] = 88888 # TypeError: 'tuple' object does not support item assignment
# # print(t[0])

# # Contain mutable objects
# v = ([1, 2, 3], [3, 2, 1])
# print(v)

# # Modifying inner list (allowed)
# v[0].append(99)
# print(v)

# # Empty and Singleton Tuple
# empty = ()
# signleton = "hello",
# print(len(empty))
# print(empty) 
# print(len(signleton)) 
# print(signleton)

# # Tuple Indexing & Slicing
# numbers = (10, 20, 30, 40, 50)
# print(numbers[2]) 
# print(numbers[:3])
# print(numbers[::-1])

# # Tuple Comparisons
# print((1, 2, 3) < (1, 2, 4))
# print([1, 2, 3] < [1, 2, 4])
# print('ABC' < 'C' < 'Pascal' < 'Python')
# print((1, 2, 3, 4) < (1, 2, 4))
# print((1, 2) < (1, 2, -1))
# print((1, 2, 3) == (1.0, 2.0, 3.0))
# print((1, 2, ('aa', 'ab')) < (1, 2, ('abc', 'a'), 4))