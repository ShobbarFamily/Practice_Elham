#ask the user for whole number
number = int(input("Please enter a whole number: "))

#use the modulus operatior (%) to find the remainder when dividing by 2
if number % 2 == 0:
    print ("The Number " + str(number) + " is Even.")
else:
    print ("The Number " +str(number) + " is Odd.")