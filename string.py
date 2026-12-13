myString = "hello, this is a string";
myFString = print(f"This is a formatted string: {myString}");
myNewLineString = print("\nThis is a first string\nThis is a second newline string");

#String indexing, from left to right, the index starts from 0 and from right to left, the index starts from -1
newString = "Elemphant";
print(newString[1]); #printing first character of string
print(newString[-7]); #printing second character of string

#String is immutable, we cannot change the character of string using indexing, but we can change the whole string using assignment operator
#newString[1] = "a"; #this will throw an error, because string is immutable

#String Methods
print(newString.upper()); #converting string to uppercase
print(newString.lower()); #converting string to lowercase
print(newString.replace("Elemphant", "Goat")); #replacing string with another string
print(newString.split("e")); #splitting string into list of strings
print(newString.strip()); #removing whitespace from the beginning and end of string
print(newString.find("e")); #finding the index of first occurrence of character in string
print(newString.count("e")); #counting the number of occurrences of character in string
print(newString.startswith("E")); #checking if string starts with a character
print(newString.endswith("t")); #checking if string ends with a character
print(newString.isalpha()); #checking if string contains only alphabets
print(newString.isdigit()); #checking if string contains only digits
print(newString.isalnum()); #checking if string contains only alphanumeric characters
print(newString.islower()); #checking if string is in lowercase
print(newString.isupper()); #checking if string is in uppercase
print(newString.isspace()); #checking if string contains only whitespace
print(newString.title()); #converting string to title case
print(newString.capitalize()); #converting first character of string to uppercase and rest to lowercase
print(newString.center(20)); #centering string in a field of given width

like = "I like Python programming";
print(like.replace("programming", "coding")); #replacing substring with another substring

#String formatting
f_name = "Mahadi";
l_name = "Hasan";
age = 30;

print("I am {first_name} {last_name} and I am {my_age} years old.".format(first_name = f_name, last_name= l_name, my_age = age)); #using format method or
print(f"I am {f_name} {l_name} and I am {age} years old."); #using f-string formatting