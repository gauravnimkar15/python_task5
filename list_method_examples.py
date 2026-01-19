
# 1. append(x)
# Adds an item to the end of the list.
# ==========================================
print("--- 1. append(x) ---")

# 1. Simple List: Add string
l = ['a', 'b', 'c']
l.append('d')
print(f"1. {l}")

# 2. Simple List: Add number
l = [1, 2, 3]
l.append(4)
print(f"2. {l}")

# 3. Range List: Add next number
l = list(range(1, 5))
l.append(5)
print(f"3. {l}")

# 4. Range List: Add different type
l = list(range(1, 5))
l.append('end')
print(f"4. {l}")

# 5. Stepped Range: Add matching step
l = list(range(0, 10, 2))
l.append(10)
print(f"5. {l}")

# 6. Stepped Range: Add non-matching
l = list(range(0, 10, 5)) # [0, 5]
l.append(99)
print(f"6. {l}")

# 7. Nested List: Add new inner list
l = [['a', 'b'], [1, 2]]
l.append([True, False])
print(f"7. {l}")

# 8. Nested List: Add simple element
l = [['x', 'y'], ['z']]
l.append('w')
print(f"8. {l}")

# 9. Complex: Add to inner list (by access)
l = [list(range(3)), ['a']]
l[0].append(3)
print(f"9. {l}")

# 10. Complex: Append the list to itself (Circular ref)
l = [1, 2]
l.append(l)
print(f"10. Circular Append: {l} (check last element id)")
print("-" * 20)


# ==========================================
# 2. extend(iterable)
# Extends the list by appending all the items from the iterable.
# ==========================================
print("--- 2. extend(iterable) ---")

# 1. Simple: Join two lists
l = ['a', 'b']
l.extend(['c', 'd'])
print(f"1. {l}")

# 2. Simple: Extend with tuple
l = [1, 2]
l.extend((3, 4))
print(f"2. {l}")

# 3. Range: Extend with another range
l = list(range(3))
l.extend(range(3, 6))
print(f"3. {l}")

# 4. Range: Extend with string (iterable of chars)
l = list(range(3))
l.extend("ABC")
print(f"4. {l}")

# 5. Stepped: Extend with list
l = list(range(0, 5, 2))
l.extend([10, 11])
print(f"5. {l}")

# 6. Stepped: Extend with set (order not guaranteed)
l = list(range(0, 5, 2))
l.extend({8, 9})
print(f"6. {l}")

# 7. Nested: Add multiple sub-lists
l = [[1], [2]]
l.extend([[3], [4]])
print(f"7. {l}")

# 8. Nested: Extend flattening a sub-list logic
l = [['root']]
l.extend(['branch1', 'branch2'])
print(f"8. {l}")

# 9. Complex: Extend inner list
l = [list(range(2)), ['a']]
l[0].extend([2, 3])
print(f"9. {l}")

# 10. Complex: Extend with dict keys
l = ['keys:']
l.extend({'name': 'John', 'age': 30})
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 3. insert(i, x)
# Inserts an item at a given position.
# ==========================================
print("--- 3. insert(i, x) ---")

# 1. Simple: Insert at beginning
l = ['b', 'c']
l.insert(0, 'a')
print(f"1. {l}")

# 2. Simple: Insert in middle
l = [1, 3]
l.insert(1, 2)
print(f"2. {l}")

# 3. Range: Insert at index 1
l = list(range(5))
l.insert(1, 99)
print(f"3. {l}")

# 4. Range: Insert at end (like append)
l = list(range(3))
l.insert(len(l), 3)
print(f"4. {l}")

# 5. Stepped: Insert negative index
l = list(range(0, 10, 2)) # [0, 2, 4, 6, 8]
l.insert(-1, 99) # Inserts before last element
print(f"5. {l}")

# 6. Stepped: Insert out of bounds (appends)
l = list(range(0, 6, 2))
l.insert(100, 999)
print(f"6. {l}")

# 7. Nested: Insert new sub-list
l = [[1], [3]]
l.insert(1, [2])
print(f"7. {l}")

# 8. Nested: Insert string into nested structure
l = [['x'], ['z']]
l.insert(1, 'y')
print(f"8. {l}")

# 9. Complex: Insert into inner list
l = [list(range(3)), ['a']]
l[1].insert(0, 'Start')
print(f"9. {l}")

# 10. Complex: Insert None
l = [1, 2, 3]
l.insert(0, None)
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 4. remove(x)
# Removes the first item from the list whose value is equal to x.
# ==========================================
print("--- 4. remove(x) ---")

# 1. Simple: Remove string
l = ['a', 'b', 'c', 'b']
l.remove('b') # Removes first 'b'
print(f"1. {l}")

# 2. Simple: Remove number
l = [10, 20, 30]
l.remove(20)
print(f"2. {l}")

# 3. Range: Remove element
l = list(range(5))
l.remove(0)
print(f"3. {l}")

# 4. Range: Remove calculated value
l = list(range(5))
l.remove(2+2) # Removes 4
print(f"4. {l}")

# 5. Stepped: Remove existing
l = list(range(0, 10, 2))
l.remove(6)
print(f"5. {l}")

# 6. Stepped: Try/Except remove non-existing
l = list(range(0, 10, 2))
try:
    l.remove(5)
except ValueError as e:
    print(f"6. Error caught: {e}")

# 7. Nested: Remove specific sub-list
l = [[1], [2], [3]]
l.remove([2])
print(f"7. {l}")

# 8. Nested: Remove element inside sub-list
l = [[1, 2, 3], [4]]
l[0].remove(2)
print(f"8. {l}")

# 9. Complex: Remove list from mixed list
l = [list(range(3)), 'text']
l.remove([0, 1, 2])
print(f"9. {l}")

# 10. Complex: Remove first occurrence of duplicate
l = [1, list(range(2)), 1]
l.remove(1)
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 5. pop([i])
# Removes the item at the given position in the list, and returns it.
# ==========================================
print("--- 5. pop([i]) ---")

# 1. Simple: Pop last (default)
l = ['a', 'b', 'c']
val = l.pop()
print(f"1. Popped: {val}, List: {l}")

# 2. Simple: Pop first
l = [1, 2, 3]
val = l.pop(0)
print(f"2. Popped: {val}, List: {l}")

# 3. Range: Pop specific index
l = list(range(10))
val = l.pop(5)
print(f"3. Popped: {val}, List: {l}")

# 4. Range: Pop with negative index
l = list(range(5)) # [0, 1, 2, 3, 4]
val = l.pop(-2) # 3
print(f"4. Popped: {val}, List: {l}")

# 5. Stepped: Pop multiple times
l = list(range(0, 10, 2))
l.pop()
l.pop()
print(f"5. List after 2 pops: {l}")

# 6. Stepped: Pop from empty (Error handler)
l = []
try:
    l.pop()
except IndexError as e:
    print(f"6. Error caught: {e}")

# 7. Nested: Pop sub-list
l = [[1], [2], [3]]
val = l.pop(1)
print(f"7. Popped: {val}, List: {l}")

# 8. Nested: Pop from inner list
l = [[1, 2, 3], [4]]
l[0].pop() # Removes 3
print(f"8. {l}")

# 9. Complex: Pop and append elsewhere
l = [list(range(3)), []]
val = l[0].pop(0)
l[1].append(val)
print(f"9. Moved item: {l}")

# 10. Complex: Pop logic
l = [10, 20, 30]
# Pop index calculated by value of another
idx = 1
l.pop(idx)
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 6. clear()
# Removes all items from the list.
# ==========================================
print("--- 6. clear() ---")

# 1. Simple
l = [1, 2, 3]
l.clear()
print(f"1. {l}")

# 2. Range
l = list(range(100))
l.clear()
print(f"2. {l}")

# 3. Stepped
l = list(range(0, 50, 5))
l.clear()
print(f"3. {l}")

# 4. Nested
l = [[1], [2]]
l.clear()
print(f"4. {l}")

# 5. Inner list clear
l = [[1, 2], [3, 4]]
l[0].clear()
print(f"5. {l}")

# 6. Complex structure
l = [list(range(5)), "Keep me? No"]
l.clear()
print(f"6. {l}")

# 7. Already empty
l = []
l.clear()
print(f"7. {l}")

# 8. Comparison with del
l = [1, 2, 3]
del l[:] # Equivalent to clear
print(f"8. (Using del[:]): {l}")

# 9. Clear reference (affects other refs?)
l1 = [1, 2]
l2 = l1
l2.clear()
print(f"9. l1 after l2.clear(): {l1}")

# 10. Complex nested clear
l = [ {'a':1}, [1,2] ]
l.clear()
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 7. index(x[, start[, end]])
# Returns zero-based index of the first item whose value is equal to x.
# ==========================================
print("--- 7. index(x) ---")

# 1. Simple
l = ['a', 'b', 'c']
print(f"1. Index of 'b': {l.index('b')}")

# 2. Numbers
l = [10, 20, 30, 20]
print(f"2. Index of 20: {l.index(20)}")

# 3. Range
l = list(range(10))
print(f"3. Index of 5: {l.index(5)}")

# 4. Stepped
l = list(range(0, 20, 2)) # 0, 2, 4, 6...
print(f"4. Index of 6: {l.index(6)}")

# 5. Start argument
l = ['a', 'b', 'a', 'c']
print(f"5. Index of 'a' after pos 1: {l.index('a', 1)}")

# 6. Start and End arguments
l = list(range(10))
# Look for 5 between index 3 and 7
print(f"6. Index of 5 in range(3,7): {l.index(5, 3, 7)}")

# 7. Nested: Find list
l = [[1], [2], [3]]
print(f"7. Index of [2]: {l.index([2])}")

# 8. Not found error
l = [1, 2, 3]
try:
    l.index(99)
except ValueError:
    print("8. 99 not found")

# 9. Complex inner search
l = [list(range(3)), [3, 4]]
print(f"9. Index of [0,1,2]: {l.index([0,1,2])}")

# 10. Searching for mixed type
l = [1, "1", 1.0]
# Note: 1 == 1.0 is True in Python
print(f"10. Index of 1.0 (matches 1): {l.index(1.0)}")
print("-" * 20)


# ==========================================
# 8. count(x)
# Returns the number of times x appears in the list.
# ==========================================
print("--- 8. count(x) ---")

# 1. Simple string
l = ['a', 'b', 'a', 'c', 'a']
print(f"1. Count of 'a': {l.count('a')}")

# 2. Simple numbers
l = [1, 2, 1, 2, 3]
print(f"2. Count of 1: {l.count(1)}")

# 3. Range (unique usually)
l = list(range(5))
print(f"3. Count of 3: {l.count(3)}")

# 4. Stepped
l = list(range(0, 10, 2))
print(f"4. Count of 5 (odd): {l.count(5)}")

# 5. Nested count
l = [[1], [1], [2]]
print(f"5. Count of [1]: {l.count([1])}")

# 6. Inner list count
l = [1, 2, 3]
l.extend([1, 2])
print(f"6. Count of 2: {l.count(2)}")

# 7. Complex booleans
l = [True, False, 1, 0]
# True == 1, False == 0
print(f"7. Count of True (includes 1): {l.count(True)}")

# 8. Empty list
l = []
print(f"8. Count in empty: {l.count(1)}")

# 9. Tuple as element
l = [(1,2), (1,2), (3,4)]
print(f"9. Count of (1,2): {l.count((1,2))}")

# 10. Large list (manual repeat)
l = [5] * 10
print(f"10. Count of 5: {l.count(5)}")
print("-" * 20)


# ==========================================
# 9. sort(key=..., reverse=...)
# Sorts the items of the list in place.
# ==========================================
print("--- 9. sort() ---")

# 1. Simple strings
l = ['c', 'a', 'b']
l.sort()
print(f"1. Sorted: {l}")

# 2. Simple numbers
l = [3, 1, 4, 1, 5]
l.sort()
print(f"2. Sorted: {l}")

# 3. Reverse argument
l = [1, 2, 3, 4, 5]
l.sort(reverse=True)
print(f"3. Reverse sorted: {l}")

# 4. Key argument (len)
l = ['apple', 'bat', 'cat', 'banana']
l.sort(key=len)
print(f"4. Sorted by len: {l}")

# 5. Key argument (abs) - Range with negatives
l = list(range(-5, 5))
l.sort(key=abs)
print(f"5. Sorted by abs: {l}")

# 6. Nested Lists (sorts by 1st element, then 2nd...)
l = [[2, 1], [1, 2], [1, 1]]
l.sort()
print(f"6. Sorted nested: {l}")

# 7. Sort method returns None
l = [3, 2, 1]
result = l.sort()
print(f"7. Return value of sort is: {result}")

# 8. Sort mixed types (error usually, but here strict strings)
l = ['10', '1', '2']
l.sort()
print(f"8. Lexicographical sort of numbers-as-strings: {l}")

# 9. Complex: Sort by second element of inner list
l = [['a', 3], ['b', 1], ['c', 2]]
l.sort(key=lambda x: x[1])
print(f"9. Custom key sort: {l}")

# 10. Already sorted check
l = list(range(5))
l.sort()
print(f"10. Already sorted: {l}")
print("-" * 20)


# ==========================================
# 10. reverse()
# Reverses the elements of the list in place.
# ==========================================
print("--- 10. reverse() ---")

# 1. Simple
l = [1, 2, 3]
l.reverse()
print(f"1. {l}")

# 2. Strings
l = ['a', 'b', 'c']
# Method 10, Ex 2
l.reverse()
print(f"2. {l}")

# 3. Range
l = list(range(5))
l.reverse()
print(f"3. {l}")

# 4. Stepped Range
l = list(range(0, 10, 2))
l.reverse()
print(f"4. {l}")

# 5. Nested
l = [[1], [2], [3]]
l.reverse()
print(f"5. {l}")

# 6. Palindrome check help
l = [1, 2, 1]
orig = l.copy()
l.reverse()
print(f"6. Is palindrome: {l == orig}")

# 7. Complex structure
l = [list(range(2)), "mid", {'a':1}]
l.reverse()
print(f"7. {l}")

# 8. Single element
l = [1]
l.reverse()
print(f"8. {l}")

# 9. Empty list
l = []
l.reverse()
print(f"9. {l}")

# 10. Large range
l = list(range(100, 105))
l.reverse()
print(f"10. {l}")
print("-" * 20)


# ==========================================
# 11. copy()
# Returns a shallow copy of the list.
# ==========================================
print("--- 11. copy() ---")

# 1. Simple
l1 = [1, 2, 3]
l2 = l1.copy()
print(f"1. Is new object: {l1 is not l2}, Equal: {l1 == l2}")

# 2. String list
l1 = ['a', 'b']
l2 = l1.copy()
l2.append('c')
print(f"2. Original unmodified: {l1}, Copy: {l2}")

# 3. Range list
l1 = list(range(5))
l2 = l1.copy()
print(f"3. {l2}")

# 4. Nested (Shallow copy warning)
l1 = [[1], [2]]
l2 = l1.copy()
l2[0].append(99) # Modifies INNER list which is shared
print(f"4. Shallow copy effect - l1: {l1}, l2: {l2}")

# 5. Mixed types
l1 = [1, "two", 3.0]
l2 = l1.copy()
print(f"5. {l2}")

# 6. Slicing equivalent
l1 = [1, 2, 3]
l2 = l1[:] # Same as copy
print(f"6. Slicing vs Copy equal: {l1 == l2}")

# 7. Constructor equivalent
l1 = [1, 2]
l2 = list(l1)
print(f"7. list() vs Copy equal: {l1 == l2}")

# 8. Copying empty list
l1 = []
l2 = l1.copy()
print(f"8. Empty copy: {l2}")

# 9. Complex list
l1 = [list(range(3)), {'x': 1}]
l2 = l1.copy()
print(f"9. {l2}")

# 10. Large list copy
l1 = list(range(1000, 1005))
l2 = l1.copy()
print(f"10. {l2}")
print("-" * 20)
