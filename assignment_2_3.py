## id() function
## id returns memory address of the object and it is uniqe for each object. 
## Two variables holding same value will have same memory address if they are immutable objects like int, float, string, tuple etc.

a = 10.5
b = 10.5

print("id of a:", id(a))
print("id of b:", id(b))

##output :
##id of a: 140736071706008
##id of b: 140736071706008