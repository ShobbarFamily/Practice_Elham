#set the currrent year
current_year = 2026

#ask the user for their name
name = input("Please Enter Your Name: ")

#ask the user for their birth year and convert it to an integer (whole number)
birth_year = int(input("Please Enter Your Birth Year: "))

#calculate the user's age by sbtracting their birth year from the current year
age = current_year - birth_year

#display the user's name and age
print("Hello, " + name + "! You are " + str(age) + " years old.")
