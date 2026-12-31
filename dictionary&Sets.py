#01-01-27   HAPPY NEW YEAR 2027

#Dictionary and Sets


#Dictionary is a collection which is unordered, changeable and indexed. In Python dictionaries are written with curly brackets, and they have keys and values.
my_dict = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(my_dict)  # Output: {'name': 'John', 'age': 30, 'city': 'New York'}


#nested dictionary - A nested dictionary is a dictionary that contains another dictionary as a value. This allows you to create more complex data structures.
#example - creating a nested dictionary
nested_dict = {
    "person1": {
        "name": "John",
        "age": 30,
        "city": "New York"
    },
    "person2": {
        "name": "Jane",
        "age": 25,
        "city": "Los Angeles"
    }
}
print(nested_dict)  # Output: {'person1': {'name': 'John', 'age': 30, 'city': 'New York'}, 'person2': {'name': 'Jane', 'age': 25, 'city': 'Los Angeles'}}

#dictionary methods - Python provides several built-in methods for dictionaries, such as keys(), values(), items(), get(), update(), pop(), popitem(), clear(), and more.
#meaning of some methods:
#keys() - Returns a view object that displays a list of all the keys in the dictionary
#values() - Returns a view object that displays a list of all the values in the dictionary
#items() - Returns a view object that displays a list of all the key-value pairs in the dictionary
#update() - Updates the dictionary with the key-value pairs from another dictionary or from an iterable of key-value pairs
#example of all methods
my_dict = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(my_dict.keys())   # Output: dict_keys(['name', 'age', 'city'])
print(my_dict.values()) # Output: dict_values(['John', 30, 'New York'])
print(my_dict.items())  # Output: dict_items([('name', 'John'), ('age', 30), ('city', 'New York')])
print(my_dict.get("name"))  # Output: John
my_dict.update({"age": 31})  # Updates the age to 31
print(my_dict)  # Output: {'name': 'John', 'age': 31, 'city': 'New York'}


#sets - A set is an unordered collection of unique items. Sets are mutable, meaning you can add or remove items after creation. They are defined using curly brackets {} or the set() function.
my_set = {1, 2, 3, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}
#egnore duplicate values - Sets automatically ignore duplicate values. If you try to add a duplicate value to a set, it will not be added.
#example - adding duplicate values to a set
set = {1,2,2,3,4,4,5}
print(set)  # Output: {1, 2, 3, 4, 5}
#set is mutable but the elements of a set must be immutable. This means you can add or remove elements from a set, but the elements themselves cannot be changed. For example, you can add or remove integers, strings, or tuples from a set, but you cannot add or remove lists or dictionaries.

#set methods - Python provides several built-in methods for sets, such as add(), remove(), discard(), pop(), clear(), union(), intersection(), difference(), and more.
#example - using set methods add(),remove(), discard(),pop(), clear(), union(), intersection(), difference()
my_set = {1, 2, 3}
my_set.add(4)
print(my_set)  # Output: {1, 2, 3, 4}

my_set.remove(2)
print(my_set)  # Output: {1, 3, 4}

my_set.discard(3)
print(my_set)  # Output: {1, 4}

my_set.pop()  # Removes and returns an arbitrary element from the set
print(my_set)  # Output: {4} (the output may vary since pop()

my_set.clear()  # Removes all elements from the set
print(my_set)  # Output: set()

my_set1 = {1, 2, 3}
my_set2 = {3, 4, 5}
print(my_set1.union(my_set2))  # Output: {1, 2, 3, 4, 5}
print(my_set1.intersection(my_set2))  # Output: {3}
print(my_set1.difference(my_set2))  # Output: {1, 2}