print("Hello Python")

# Semi-Colons bad.
# White Space matters. A lot. indents/tabs/spaces vs {}
# Dybamic Variables/Loose Typing
# none vs null
# Compiled vs Interpereted


# Variables
a = 10
b = 25.5

print(a+b)

b = "ralph"

print (b)

# Concatenating Strings & Numbers
print(str(a) + b)
print(float(a))


# If we can't guarentee the type of a variable
# How can we check the type during runtime
some_var = 10 # int

theType = type(some_var)
print(theType)

if(type(some_var) == int):
    print("The var is an int")
else:
    print("The var is NOT an int")


# Strings
name = "Ralph"
lName = 'Wiggum'

html = "<div> class=''></div>"
html = '<div class=\"redBox\"></div>'

print(html)
print(name + " " + lName)


# Multi-line Strings
html = """
    <span>
        <h2>Hello</h2>
    </span>
"""

"""Strings
Multi-line Strings Comments"""

# Format Strings
fullName = name + " " + lName
fullName = f"Hello {name} {lName}"