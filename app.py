#   simple arithmetic operations

x = 8
y= 4

print(x+y) #addition
print(x-y) #subtraction
print(x*y) #multiplication
print(x/y) #division
print(x%y) #modulus

# membership operators
list1 = [1,2,3,4,5]
print(4 in list1)

#relational operators

savepassword = "646364"
givenpasword = input("enter your password : ")
if savepassword == givenpasword:
    print("login successful")
else:
    print("login failed")

# logical operators
a = 10
b =20
c=30
print(a>1 and a<9) 
