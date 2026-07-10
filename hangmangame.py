import os
import random

def clearscreen():
    os.system('cls' if os.name == 'nt' else 'clear')

def randomword():
    words = ["agentic", "converse", "tired", "lying", "truth", "karma" ]
    return random.choice(words)

def show_word(word, guessed):
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    return display

def Hangman_Game():
    word = randomword()
    guessed = []


    miss = 6
    print("\t\t -----HangMan Game-----")
    print("|--!")
    print("|  O")       
    print("| /|\\")                
    print("| /\\")
    print("|____")
    print("\n\nYou can only make SIX Mistakes\n ")
    print("Hint: Length of Word is", len(word))

    print(show_word(word, guessed))

    print("Guess Letter [1] \nOr \nGuess Word[2]")
    pick = int (input("Pick an Option:"))
    if pick == 1:
        for i in range (20): 
            print("\nWord:", show_word(word, guessed))      
            guess = input (f"Guess Number {i+1}:").lower()
            guessed.append(guess)
            if guess in word:
                position = (word.index(guess))
                print(f"Found at Position {position + 1} \n")
            else:
                miss -= 1
                print(f"Letter Not Found\nMistake Remaining: {miss} \n")
                if miss == 5:
                    print("|--!")
                    print("|  O")
                    print("| /|\\")
                    print("| /")
                    print("|____")

                if miss == 4:
                    print("|--!")
                    print("|  O")
                    print("| /|\\")
                    print("| ")
                    print("|____")

                if miss == 3:
                    print("|--!")
                    print("|  O")
                    print("| /|")
                    print("| ")
                    print("|____")

                if miss == 2:
                    print("|--!")
                    print("|  O")
                    print("|  |")
                    print("| ")
                    print("|____")

                if miss == 1:
                    print("|--!")
                    print("|  O")
                    print("| ")
                    print("| ")
                    print("|____")

                if miss == 0:
                    print("|--!")
                    print("|  ")
                    print("| ")
                    print("| ")
                    print("|____")

                    final_guess = input("Enter Your Final Guess: ")
                    if final_guess == word:
                        print("\nYou Win :D")
                        break
                    else:
                        print("Game Over! You Lost")
                        break
                
            if all(letter in guessed for letter in word):
                print(f"You Win :D \nThe Word was {word}")
                break

            

    if pick == 2:
        guessed = input("Guess the Word: ")
        if guessed == word:
            print("You Win :D")
            
        else:
            print("You Lost :( \nTry Again Later")

clearscreen()
Hangman_Game()
