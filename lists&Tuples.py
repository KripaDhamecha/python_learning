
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


#tuples - Tuples are similar to lists but are immutable, meaning their content cannot be changed after creation. They are defined using parentheses ().
my_tuple = (1, 2, 3, "four", 5.0)
print(my_tuple)  # Output: (1, 2, 3, 'four', 5.0)

#coma - Tuples can contain a single element, but you need to include a comma after the element to differentiate it from a regular value. For example, my_tuple = (5,) creates a tuple with one element.
#example - creating a single-element tuple
tuple = (5,)
print(type(tuple))  # Output: <class 'tuple'>
tuple = (5)
print(type(tuple))  # Output: <class 'int'>

#tuple methods - Tuples have fewer built-in methods compared to lists. The most commonly used methods are count() and index().
#example - using tuple methods
my_tuple = (1, 2, 3, 2, 4)
print(my_tuple.count(2))  # Output: 2
print(my_tuple.index(3))  # Output: 2

#example 
#Que- WAP to input 3 movies from user and make a list of movies and print the list.
movies = []
mov1 = input("Enter the first movie: ")
mov2 = input("Enter the second movie: ")
mov3 = input("Enter the third movie: ")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3) 
print(movies)

#example
# que- check whether a given list is palindrome or not.using copy.

list1 = [1, 2, 3, 2, 1]
list2 = list1.copy()
list2.reverse()
if list1 == list2:
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")
    
