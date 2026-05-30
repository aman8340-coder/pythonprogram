import random

number = random.randint(1, 10)

while True:
    guess = int(input("Guess a number (1-10): "))

    if guess == number:
        print("🎉 You Win!")
        break
    elif guess < number:
        print("Too Low!")
    else:
        print("Too High!")