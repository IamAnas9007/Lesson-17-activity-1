import random
playing= True 
number= str(random.randint(0, 9))
print("Guess the random number")
while playing==True:
    guess=(input("Input your guess: "))
    if number==guess:
        print("You win! the number is",end="")
        print(number)
        break
    else:
        print("The number was incorrect take another guess.")
