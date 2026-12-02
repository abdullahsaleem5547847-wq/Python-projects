import random

secret_number = random.randint(1, 100)
attempts = 0

print("1 se 100 ke darmiyan number guess karo!")

while True:
    guess = int(input("Tumhara guess: "))
    attempts += 1

    if guess < secret_number:
        print("Thora bara number try karo.")
    elif guess > secret_number:
        print("Thora chhota number try karo.")
    else:
        print(f"Sahi jawab! Tumne {attempts} guesses mein number dhoond liya.")
        break