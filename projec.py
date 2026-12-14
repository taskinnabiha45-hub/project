secret_number = 27
attempts = 5

print("Let's play a Number Guessing game! Guess a number between 1 and 50. You have 5 attempts.")

while attempts > 0 :
    guess = int(input("Enter your guess : "))
    
    if guess == secret_number :
        print("Yay! You got it correct! The number was {secret_number}!")
