
print('''
       _______                       __                  _______                                                 ______             __                                                  
/       \                     /  |                /       \                                               /      \           /  |                                                 
$$$$$$$  |  ______    _______ $$ |   __           $$$$$$$  | ______    ______    ______    ______        /$$$$$$  |  _______ $$/   _______  _______   ______    ______    _______ 
$$ |__$$ | /      \  /       |$$ |  /  |          $$ |__$$ |/      \  /      \  /      \  /      \       $$ \__$$/  /       |/  | /       |/       | /      \  /      \  /       |
$$    $$< /$$$$$$  |/$$$$$$$/ $$ |_/$$/           $$    $$/ $$$$$$  |/$$$$$$  |/$$$$$$  |/$$$$$$  |      $$      \ /$$$$$$$/ $$ |/$$$$$$$//$$$$$$$/ /$$$$$$  |/$$$$$$  |/$$$$$$$/ 
$$$$$$$  |$$ |  $$ |$$ |      $$   $$<            $$$$$$$/  /    $$ |$$ |  $$ |$$    $$ |$$ |  $$/        $$$$$$  |$$ |      $$ |$$      \$$      \ $$ |  $$ |$$ |  $$/ $$      \ 
$$ |  $$ |$$ \__$$ |$$ \_____ $$$$$$  \  __       $$ |     /$$$$$$$ |$$ |__$$ |$$$$$$$$/ $$ | __         /  \__$$ |$$ \_____ $$ | $$$$$$  |$$$$$$  |$$ \__$$ |$$ |       $$$$$$  |
$$ |  $$ |$$    $$/ $$       |$$ | $$  |/  |      $$ |     $$    $$ |$$    $$/ $$       |$$ |/  |        $$    $$/ $$       |$$ |/     $$//     $$/ $$    $$/ $$ |      /     $$/ 
$$/   $$/  $$$$$$/   $$$$$$$/ $$/   $$/ $$/       $$/       $$$$$$$/ $$$$$$$/   $$$$$$$/ $$/ $$/          $$$$$$/   $$$$$$$/ $$/ $$$$$$$/ $$$$$$$/   $$$$$$/  $$/       $$$$$$$/  
                                        $/                           $$ |                    $/                                                                                   
                                                                     $$ |                                                                                                         
                                                                     $$/                                                                                                          
''')

#game loop


import hands
import computer_play

hand_choices = [hands.rock, hands.paper, hands.scissors]

computer_select = computer_play.computer_choice()

#game play fuction
def game_play():
    player_points = 0
    computer_points = 0
    #while loop which will loop through grame while requirements are met
    while player_points != 2 and computer_points != 2:
        #player slects game options
        human_choice = input("Choose a hand: Rock, Paper, or Scissors? ").lower()
        #conditional statements that will select the hand gestor based on index
        if human_choice == "rock":
            print( hand_choices[0])
            human_select = hand_choices[0]
        elif human_choice == "paper":
            print( hand_choices[1])
            human_select = hand_choices[1]
        elif human_choice == "scissors":
            print( hand_choices[2])
            human_select = hand_choices[2]
        else:
            print("Invalid input. Please try again.")
        print(computer_select)

        #conditional statements that will determine the winner
        if human_select == computer_select:
            player_points += 0
            computer_points += 0
        elif human_select == hand_choices[0] and computer_select == hand_choices[2]:
            player_points += 1
        elif human_select == hand_choices[1] and computer_select == hand_choices[0]:
            player_points += 1
        elif human_select == hand_choices[2] and computer_select == hand_choices[1]:
            player_points += 1
        else:
            computer_points += 1

    print(player_points)
    print(computer_points)
    if player_points > computer_points:
        print("You win!")
    elif player_points == computer_points:
        print("Tie!")
    else:
        print("You lose!")
    #conditional staments taht will decide if run game again or not based on players choice    
    play_again = input("Do you want to play again? (yes/no) ").lower()
    if play_again == "yes" or play_again == "y":
        game_play()
    elif play_again == "no" or play_again == "n":
        print("Goodbye!")
    else:
        print("Invalid input. Goodbye!")
        

game_play()