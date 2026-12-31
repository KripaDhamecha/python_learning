31-12-26
# string
# string = "chai and code"
# len(string) - which calculates the length of the string,where len() is a built-in function in Python that returns the number of characters in the string. In this case, it will return 13, as there are 13 characters in "chai and code"including spaces.


# indexing - indexing is a way to access individual characters in a string using their position or index. In Python, indexing starts from 0 for the first character, 1 for the second character, and so on. 
str = "kripa"
ch = str[0]  # accessing the first character 'k'
print(ch)  # Output: k


# slicing - slicing is a technique used to extract a portion of a string by specifying a range of indices. It allows you to create a new string that contains a subset of characters from the original string. The syntax for slicing is str[start:end], where start is the index of the first character to include (inclusive) and end is the index of the first character to exclude (exclusive).
str = "kripa"
substring = str[1:4]  # extracting characters from index 1 to 3
print(substring)  # Output: rip 

# negative  slicing - negative slicing is a technique used to extract a portion of a string by specifying negative indices. In Python, negative indices count from the end of the string, with -1 representing the last character, -2 representing the second-to-last character, and so on. The syntax for negative slicing is str[start:end], where start is the index of the first character to include (inclusive) and end is the index of the first character to exclude (exclusive).
str = "kripa"
negative_substring = str[-4:-1]  # extracting characters from index -4 to -2
print(negative_substring)  # Output: rip

#string functions - Python provides a variety of built-in functions that can be used to manipulate and analyze strings. Some commonly used string functions include:

# len() - returns the length of a string.
# lower() - converts all characters in a string to lowercase.
# upper() - converts all characters in a string to uppercase.
# endswith() - checks if a string ends with a specified suffix.
# find() - returns the index of the first occurrence of a specified substring within a string. If the substring is not found, it returns -1.
# capitalize() - capitalizes the first character of a string and converts the rest to lowercase.
# replace() - replaces occurrences of a specified substring with another substring.
# count() - counts the number of occurrences of a specified substring within a string.
# strip() - removes leading and trailing whitespace characters from a string.


#questions -input a string and print the length of the string. 
#1)---
name = input("enter your name: ")
print(len(name))
#questions -occurence of a specified $ within a string.
#2)---
name = "aamana"
print(name.count("a"))


#conditional statements - Conditional statements are used to make decisions in programming based on certain conditions. In Python, the primary conditional statements are if, elif (short for "else if"), and else. These statements allow you to execute different blocks of code depending on whether a specified condition is true or false.

#example - if statement
age = 18
if age >= 18:
    print("You are eligible to vote.")

#example - if-else statement
age = 16
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#example - if-elif-else statement
marks = 85
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
else:
    print("Grade: C")


#indentation - Indentation is the use of whitespace (spaces or tabs) at the beginning of a line of code to indicate its level of nesting within a block of code. In Python, it is a fundamental part of the syntax and is used to define the structure and hierarchy of the code.
#nested if statement - A nested if statement is an if statement that is placed inside another if statement. It allows you to create more complex decision-making structures by checking additional conditions within the outer if statement.

