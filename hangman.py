import random

def hangman():



    words=['python','java','kotlin','javascript','swift']
    choosen_word = random.choice(words)

    word_display = ['_' for _ in choosen_word]
    attempst=3

    print("WELCOME TO HANGMAN!")

    while attempst>0 and '_'in word_display:
        print("\n" + ' '.join(word_display))

        guess_letter=input('guess the letter : ')

        if guess_letter in choosen_word:

            for index,letter in  enumerate(choosen_word):

                if letter==guess_letter:        
                    word_display[index]=guess_letter

        else:
            print("That letter doesn't appear in the word")
            attempst-=1
            print(f"Attempts left: {attempst}")

    if'_'not in word_display:

        print("You guessed the word")
        print(' '.join(word_display))
        print("You survivedd!")

    else:
        
        print("You ran out of attempts.The word was: " + choosen_word)
        print("You lost!")

hangman()   
