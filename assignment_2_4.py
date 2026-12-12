## getsizeof example
## getsizeof() function is used to get the size of a variable in bytes. 
## Memory size of a variable can be different based on the type of variable and the value it holds.

import sys
Name = "Akash"

print("Size of Name variable: ", sys.getsizeof(Name))

Age = 33

print("Size of Age variable: ", sys.getsizeof(Age))

Marks = 78.98

print("Size of Marks variable: ", sys.getsizeof(Marks))

##output :
##Size of Name variable:  46
##Size of Age variable:  28
##Size of Marks variable:  24