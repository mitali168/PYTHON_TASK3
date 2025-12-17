#List of Dictionary Functions

#Accessing Data in a Dictionary:
#.get()
# Example 1: 
A = {'name': 'Mitali', 'age': 21}
val = A.get('name')
print(f'Value found: {val}')
# Example 2:
val = A.get('city', 'Not Specified')
print(f'City: {val}')

#.key()
# Example 1: Basic extraction
A = {'a': 1, 'b': 2, 'c': 3}
k = A.keys()
print(f'Keys: {k}')
# Example 2: Converting keys to a list
k_list = list(A.keys())
print(f'Keys as list: {k_list}')

#.values()
# Example 1: Basic extraction
A = {'x': 100, 'y': 200}
v = A.values()
print(f'Values: {v}')
# Example 2: Summing the values
total = sum(A.values())
print(f'Total sum: {total}')

#.items()
# Example 1: Viewing pairs
A = {'fruit': 'Apple', 'color': 'Red'}
items = A.items()
print(f'Items: {items}')
# Example 2: Looping through pairs
for k, v in A.items():
    print(f'Key: {k} -> Value: {v}')

print('-----------------------------')

#Adding And Updating Data in a Dictionary:
#.update()
# Example 1: Adding new data
A = {'name': 'Mitali'}
A.update({'age': 21})
print(f'After update: {A}')
# Example 2: Overwriting an existing value
A.update({'name': 'Ujjwal'})
print(f'After overwrite: {A}')

#.setdefault()
# Example 1: Key is missing (adds the key)
A = {'name': 'Mitali'}
A.setdefault('city', 'Nagpur')
print(f'Dictionary: {A}')
# Example 2: Key exists (returns existing value, ignores default)
val = A.setdefault('name', 'Guest')
print(f'Returned value: {val}')

print('-----------------------------')

#Removing Data from a Dictionary:
#.pop()
# Example 1: Removing an item
A = {'id': 101, 'status': 'active'}
s = A.pop('status')
print(f'Removed value: {s}, Dictionary: {A}')
# Example 2: Pop with a default if key is missing
val = A.pop('age', 'Key not found')
print(f'Result: {val}')

#popitem()
# Example 1: Basic popitem
A = {'p1': 10, 'p2': 20}
last = A.popitem()
print(f'Last item removed: {last}, Dictionary: {A}')
# Example 2: Using it on a single-item dictionary
B = {'unique': 'data'}
B.popitem()
print(f'After popitem: {B}')

print('-----------------------------')

#Copying and Creation of Dictionaries:
#.copy()
# Example 1: Creating an independent copy
A = {'score': 10}
B = A.copy()
B['score'] = 20
print(f'A: {A}, B: {B}')
# Example 2: Proving they are different objects
print(f'Are they the same object? {A is B}')

#.clear()
# Example 1: Emptying a full dictionary
A = {'a': 1, 'b': 2}
A.clear()
print(f'After clear: {A}')
# Example 2: Using clear on an already empty dict
B = {}
B.clear()
print(f'Empty B: {B}')