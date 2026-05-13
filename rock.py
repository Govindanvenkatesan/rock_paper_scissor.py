import random 


options=("rock","paper","scissors")

running = True



while running:

    
    player=None
    computer = random.choice(options)
  
    while player not in options:
        player = input('Enter the choice(rock,paper,scissors):')


    print(f"player scissor: {player}")
    print(f"Cmputer : {computer}")


    if player == computer:
        print(' it is a tie')
    elif player == 'rock' and computer == 'scissors':
        print('player won the game')
    elif player == 'paper' and computer == 'scissors':
        print('player won the game')
    elif player == 'scissor ' and computer == 'paper':
        print("the player won the game ")
    else:
        print(' the computer won')   

    if not input('play again? (y/n): ').lower() == "y":
        running = False


print("thanks for playing ")