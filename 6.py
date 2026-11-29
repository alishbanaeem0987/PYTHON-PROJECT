import random
secret =random.randint(1, 20)
tries = 0
print("I'm thinking of a number between 1 and 20...")

while True:
    guess = int(input("Take a guess: "))
    tries += 1

    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:   
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed the number {secret} in {tries} tries.")
        break
