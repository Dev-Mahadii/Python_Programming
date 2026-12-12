counter1 = 10; #creating integer variable
counter2 = 10.5 #creating float variable
counter3 = "This is a string variable" #creating string variable

print(counter1) #printing integer variable
print(counter2) #printing float variable
print(counter3) #printing string variable

#Deleting Python Variables

roman = 3; 
print(roman) #printing variable

del roman; #deleting variable
#print(roman) #printing variable after deleting it, delete the variable reference from memory, so it will throw an error if you try to print it after deleting it



#type of variable in Python

print(type(counter1)) #printing the type of variable
print(type(counter2)) #printing the type of variable
print(type(counter3)) #printing the type of variable



#type conversion in Python......

x = str(10) #converting integer to string
y = int(10.5) #converting float to integer
z = float(10) #converting integer to float

print(x) #printing the converted string variable
print(y) #printing the converted integer variable
print(z) #printing the converted float variable



#python is case sensitive language, so variable names are case sensitive

age = 30;
Age = 40;

print(age) #printing variable
print(Age) #printing variable



#variable assignment

a=b=c=50; #assigning same value to multiple variables
x,y,z = 10,20,30; #assigning multiple values to multiple variables

print(a,b,c) #printing variables
print(x,y,z) #printing variables



#assigning values to variables of different data types in a single line

width = 30;
height = 15.6;

area = width * height; #calculating area of rectangle
perimeter = 2 * (width + height); #calculating perimeter of rectangle

print("Area of rectangle is: ", area) #printing area of rectangle
print("Perimeter of rectangle is: ", perimeter) #printing perimeter of rectangle


#python local variable, which is defined inside a function and can only be accessed inside that function

def sum(x,y):
    return x + y; #returning sum of two numbers
print(sum(10,20)) #printing sum of two numbers

#python global variable, which is defined outside a function and can be accessed inside a function

x=15
y=20
def sum():
    sum = x+y;
    return sum;
print(sum()) #printing sum of two numbers


