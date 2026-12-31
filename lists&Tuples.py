
#31-12-26

# Lists and Tuples in Python
#lists - Lists are ordered collections of items that can be of different types. They are mutable, meaning you can change their content after creation. Lists are defined using square brackets [].
my_list = [1, 2, 3, "four", 5.0]
print(my_list)  # Output: [1, 2, 3, 'four', 5.0]

#strings are immutable - Strings are sequences of characters and are immutable, meaning their content cannot be changed after creation. They are defined using single or double quotes.
#lists are mutable - Lists can be modified after creation. You can add, remove, or change elements in a list.
#example - modifying a list
my_list = [1, 2, 3, "four", 5.0]
my_list[3] = "six"
print(my_list)  # Output: [1, 2, 3, 'six', 5.0]

#list slicing - Similar to strings, you can slice lists to extract a portion of the list. The syntax is list[start:end], where start is the index of the first element to include (inclusive) and end is the index of the first element to exclude (exclusive).

#list methods - Python provides several built-in methods for lists, such as append(), extend(), insert(), remove(), pop(), index(), count(), sort(), reverse(), and more.

#example - using list methods
my_list = [1, 2, 3]
my_list.append(4)  # Adds 4 to the end of the list
print(my_list)  # Output: [1, 2, 3, 4]
