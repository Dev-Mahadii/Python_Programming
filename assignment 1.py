#Q1. Simple Calculator Program
x = input("Enter first number: ");
y = input("Enter second number: ");

p = int(x);
q = int(y);

sum = p+q;
subtraction = p-q;
Multiplication = p*q;
division = p/q;

print("sum is: ", sum);
print("subtrantion is: ", subtraction);
print("Product is: ", Multiplication);
print("division is: ", division);



#Q2. User Introduction Program
name = str(input("Enter your name: ")); #name input from user
city = str(input("Enter your city: ")); #city input from user
hobby = str(input("What is your hobby? ")); #hobby input from user

print("Hello " + name + "!" + " You live in " + city + " and you enjoy " + hobby + ".");



#Q3
temperature = input("Enter the temperature in celsius: ");
celsius = float(temperature);

fahrenheit = (celsius*(9/5)+32);

print(f"Temperature in Fahrenheit is: {fahrenheit}\u00b0F");



#Q4
item_name = input("Item name: ");
item_price = float(input("Item price: "));
item_qty = int(input("Item quantity: "));


Total = int(item_price*item_qty);

print(f"Total Bill for {item_name} = {Total}");



#Q5
s_name = input("Enter student name: ");
class_section = input("Enter student class and section: ");
school_name = input("Enter scchool name: ");

print(f"\n\n----- STUDENT ID CARD -----\nName: {s_name}\nClass: {class_section}\nSchool: {school_name}\n-----------------------------------")
