import random
# secret_number = random.randint(1 , 10)
# guess_number = int(input("guess the number :" ))
# if guess_number == secret_number:
#     print("you nailed it you guessed it correct")
# else:
#     print("the number is not correct:" , secret_number)

# let's create the upper version of the same game

print("Lets start the game you have only 8 chances to guess the correct number")
# let's create the variables that can hold the lower value and the higher value
lower_value = int(input("Input the lower value:"))
higher_value = int(input("input the higher value:"))
# now lets use the radient
random_number = random.randint(lower_value , higher_value)
# now let's work on chance like how many chance I want to give the guesser
chances_number = 8
guessed_values = 0
while guessed_values < chances_number:
    guessed_values += 1
    guessed_number = int(input("now guess the number and remember you have only 8 chance so be care full:"))
    if guessed_number == random_number:
        print("you are right you guessed the right number under the 8 attempts greate job")
        break
    elif guessed_values >= chances_number and guessed_values != random_number:
        print("you have reached the limit ")
    elif guessed_number>random_number:
        print("the number is to high try the lower number")
    elif guessed_number < random_number:
        print("the number is too low guess the higher number")
