##output prediction
##output of below code is True because both a and b hold the same value under int. Therefore, they will have the same memory address.

a = 10
b = 10

print(id(a) == id(b))

##output : True