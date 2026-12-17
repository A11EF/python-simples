# thats a simple python code
a = 5 + 4 
print(a)
# Now a simple code to show de type of a variable
b = "Hello, World!"
c = 3.14
d = True
print(type(a))
print(type(b))
print(type(c))
print(type(d))
# Now a simple code to show the use of a input function
name = input("Enter your name: ")
print("Hello, " + name + "!")
idade = int(input("Enter your age: "))
print("You are " + str(idade) + " years old.")
# Now a simple code to show concatenation of strings
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
full_name = first_name + " " + last_name
print("Your full name is: " + full_name)
#  now some operations with numbers
num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
sum_result = num1 + num2
sub_result = num1 - num2
mul_result = num1 * num2
div_result = num1 / num2

print("The sum of " + str(num1) + " and " + str(num2) + " is: " + str(sum_result))
print("The difference of " + str(num1) + " and " + str(num2) + " is: " + str(sub_result))
print("The product of " + str(num1) + " and " + str(num2) + " is: " + str(mul_result))
print("The quotient of " + str(num1) + " and " + str(num2) + " is: " + str(div_result))

toupper_name = full_name.upper()
print("Your full name in uppercase is: " + toupper_name)
replace_name = full_name.replace(" ", "_")
print("Your full name with underscores is: " + replace_name)
strip_name = full_name.strip()
print("Your full name without leading or trailing spaces is: " + strip_name)

list_frases = ["Hello", "World", "Python", "is", "awesome"]
print("The list of phrases is: " + str(list_frases))

split_frases = "Python is a great programming language".split()
print("The split phrases are: " + str(split_frases))

split_frases2 = "Python,is,a,great,programming,language".split(",")
print("The split phrases with comma are: " + str(split_frases2))

print_with_format = "My name is {} and I am {} years old.".format(full_name, idade)
print(print_with_format)

f_string = f"My name is {full_name} and I am {idade} years old."
print(f_string)

# some list operations
my_discription = ["I am a programmer", "I love coding", "Python is my favorite language"]
print("The list of my description is: " + str(my_discription))

#  some operations with list
my_discription.append("I enjoy learning new things")
print("The updated list of my description is: " + str(my_discription))

print ("The first item in the list is: " + my_discription[0])
print ("The last item in the list is: " + my_discription[-1])


print ("The length of the list is: " + str(len(my_discription)))
print (index := my_discription.index("I love coding"))
my_discription.append("I love coding")
print (index := my_discription.index("I love coding"))
my_discription.remove("I love coding")
print ("The updated list of my description is: " + str(my_discription))
my_discription.sort()
print ("The sorted list of my description is: " + str(my_discription))
my_discription.reverse()
print ("The reversed list of my description is: " + str(my_discription))
another = my_discription.copy()
another.remove("I enjoy learning new things")
print ("The copied list is: " + str(another))
another.clear()
print ("The cleared list is: " + str(another))

# some operations with tuples
my_tuple = ("I am a programmer", "I love coding", "Python is my favorite language")
print("The tuple of my description is: " + str(my_tuple))

# more operations with tuples
print ("The first item in the tuple is: " + my_tuple[0])
print ("The last item in the tuple is: " + my_tuple[-1])
print ("The length of the tuple is: " + str(len(my_tuple)))

# some operations with sets
my_set = {"I am a programmer", "I love coding", "Python is my favorite language"}
print("The set of my description is: " + str(my_set))

print ("The length of the set is: " + str(len(my_set)))
ex_set = {"true", "false", "maybe",1}
print("The example set is: " + str(ex_set))

# some operations with dictionaries
my_dict = {"name": full_name, "age": idade, "description": my_discription}
print("The dictionary of my description is: " + str(my_dict))
# some operations with conditional statements
if idade < 18:
    print("You are a minor.")
elif idade >= 18 and idade < 65:
    print("You are an adult.")
else:
    print("You are a senior.")
# some operations with for and while loops
movie_avaliations = ["1 - The Shawshank Redemption", "2 - The Godfather", "3 - The Dark Knight", "4 - Pulp Fiction", "5 - The Lord of the Rings: The Return of the King"]
choice = int(input("Enter a number between 1 and 5 to choose a movie: "))
if choice >= 1 and choice <= 5:
    print("You chose: " + movie_avaliations[choice - 1])
    note = int(input("Enter a note between 1 and 10 to rate the movie: "))
    if note >= 1 and note <= 10:
        print("You rated the movie with a note of: " + str(note))
    else:
        print("Invalid note. Please enter a number between 1 and 10.") 
for i in range(1, 6):
    print("Movie " + str(i) + ": " + movie_avaliations[i - 1])
while True:
    choice = int(input("Enter a number between 1 and 5 to choose a movie (0 to exit): "))
    if choice == 0:
        print("Exiting the program.")
        break
    elif choice >= 1 and choice <= 5:
        print("You chose: " + movie_avaliations[choice - 1])
        note = float(input("Enter a note between 1 and 10 to rate the movie: "))
        if note >= 1 and note <= 10:
            print("You rated the movie with a note of: " + str(note))
        else:
            print("Invalid note. Please enter a number between 1 and 10.") 
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
        
