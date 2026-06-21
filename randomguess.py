import random
 
number_guess=random.randint(1,100)
while True:
    try:
        guess= int(input('Guess the Number between 1 and 100: '))
    
        if guess<number_guess:
            print('Too Low!!')
        elif guess>number_guess:
             print('Too High!!')
        else:
            print("Congratulation!!You Guessed The Number.")
            break
    except ValueError:
        print('Please Enter a valid Number')
    


 
    
 