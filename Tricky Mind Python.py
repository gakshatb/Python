# 1) Mutable default argument (Python)
def add(item, lst=[]):
    lst.append(item)
    return lst
print(add(1))   # -> [1]
print(add(2))   # -> [1, 2]  <- surprise: list persists between calls
print(add(3, []))  # -> [3]  <- explicit new list works


# 2) Late binding closure (Python)
funcs = []
for i in range(3):
    def f():
        return i
    funcs.append(f)

print([fn() for fn in funcs])  # -> [2, 2, 2]

# 3) Floating point surprise (Python or JS)
print(0.1 + 0.2 == 0.3)   # -> False
print(0.1 + 0.2)         # -> 0.30000000000000004


# 4) Test for mutable default argument behavior
def f(x=[]):
    x.append(len(x))
    return x
print(f(), f(), f())


# 5) Test for is vs ==
a = 256
b = 256
print(a is b)   # True
a = 257
b = 257
print(a is b)   # False


# 6) Boolean arithmetic
print(True + True + False)


# 7) List multiplication and mutability
matrix = [[0] * 3] * 3
matrix[0][0] = 1
print(matrix)

# 8) Chained assignment
a, b = b, a = 1, 2
print(a, b)

# 9) Empty tuple with any() and all()
x = (False,) * 3
print(any(x), all(x))

# 10) min/max with mixed arguments
print(min(max(False, -3, -4), 7, 8))

# 11) Set behavior with unhashable types
s = set()
s.add(1)
s.add(1.0)
s.add((1, 2))
print(s)

# 12) Dictionary key mutation
d = {}
d[1] = 1
key = [2]
try:
    d[key] = 2  # This will raise a TypeError
except TypeError as e:
    print(f"Error: {e}")
print(d)

# 13) Keyword list
import keyword
print(f"The list of keywords contains {len(keyword.kwlist)} items: ")
print(keyword.kwlist)

# 14) Nonlocal variable modification
def outer():
    x = 10
    def inner():
        nonlocal x
        x += 5
        return x
    return inner
closure = outer()
print(closure())  # -> 15
print(closure())  # -> 20

# 15) Collections module behavior
from collections import Counter, OrderedDict, defaultdict
c = Counter(a=4, b=2)
print(c.most_common(1))
c.subtract({'a': 5, 'b': 1})
print(c)
d = OrderedDict([('a', 1), ('b', 2), ('c', 3)])
d.move_to_end('b', last=False)
print(d)

# 16) Exception handling with undefined variable
try:
    a = 10
    print(a + undefined_variable)
    print("No error occurred")
except KeyError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Some other error occurred: {e}")
else:
    print("Executed without errors")
finally:
    print("Always executed")


#17) Loop with continue statement 
for i in range(3):
    if i == i:
        continue
    print(i)


#18) Lambda late binding issue
funcs = []
for animal in ["Cat", "Dog", "Bird"]:
    funcs.append(lambda: animal)
print([f() for f in funcs])


#19) Object identity and interning
ids = {id(True) for i in range(500)}
print(ids)
ids = {id("1000") for i in range(500)}
print(ids)
ids = {id(int("1000")) for i in range(5)}
print(ids)
ids = {id(int("1000")) for i in range(500)}
print(ids)


#20) String concatenation and immutability
def f(s=""):
    s += "a"
    return s
print(f())
print(f(), f())

#21) Loop variable mutation
for i in range(3):
    print(i)
    i = 10
print(i)

#22) Identity vs equality with small integers
a = 100
b = 10*10
c = int("100")
d = 50 + 50
print(a is b, a is c, a == d)

#23) Boolean comparisons
print(False == False)
print(bool([]))
print(bool([]) == False)
print([] == False)


#24) Finally block behavior
def execute():
    try:
        return "Success"
    except Exception as e:
        return f"Error: {str(e)}"
    finally:
        return "Finally"
print(execute())


#25) Logical operators and short-circuiting
x = 0 or "" or [] or "hello" or 42
y = 1 and "world" and [] and "done"
print(x, y)


#26) Chained comparisons
x = (True == True) in [False]
y = True == True in [True]
print(x, y)

#27) None comparisons
print(None == False, None is False)

#28) String interning and identity
password = "123"
if password == 123:
    print("Password is correct")
else:
    print("Password is incorrect")

