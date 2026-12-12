##print value,type & memory address

from sys import getsizeof


Application_type = "Personal Loan"
ROI = 8.5
Amount = 25000

print("Application Type:", Application_type)
print("ROI:", ROI)
print("Amount:", Amount)

print("Type of Application Type:", type(Application_type))
print("Type of ROI:", type(ROI))
print("Type of Amount:", type(Amount))

print("Memory Address of Application Type:", id(Application_type))
print("Memory Address of ROI:", id(ROI))
print("Memory Address of Amount:", id(Amount))

## variable type difference

a = 10
b = 10

c = [10]
d = [10]

print("Type of a:", type(a))
print("ID of a:", id(a))
print("Type of b:", type(b))
print("ID of b:", id(b))
print("Type of c:", type(c))
print("ID of c:", id(c))
print("Type of d:", type(d))
print("ID of d:", id(d))

## getsizeof example

Name = "Akash"

print("Size of Name variable: ", sys.getsizeof(Name))

Age = 33

print("Size of Age variable: ", sys.getsizeof(Age))

Marks = 78.98

print("Size of Marks variable: ", sys.getsizeof(Marks))

##output prediction

a = 10
b = 10

print(id(a) == id(b))
