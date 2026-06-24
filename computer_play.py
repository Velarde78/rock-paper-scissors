import hands
import random

computer_options = [hands.rock, hands.paper, hands.scissors]

#Function for the computer to randomly select and index and select rock, paper or scissors
def computer_choice():
    random_index = random.randint(0,2)
    computer_choose = computer_options[random_index]
    return computer_choose
    
