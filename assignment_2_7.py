## input function always returns string because input is always taken as string. 
## Therefore, we need to convert it into int or float if we want to perform arithmetic operations on it.

from typing import Type


a = input("Enter a number: ")

print("Type of a: ", type(a))

###output :
##Enter a number: 5
##Type of a:  <class 'str'>

## We can convert input string to another datatype by doing typecasting.

b = int(input("Enter a number: "))

print("Type of b: ", type(b))