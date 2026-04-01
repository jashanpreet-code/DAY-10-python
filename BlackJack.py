import random
import os

def clear():
    # Works on both Windows and Unix systems
    os.system('cls' if os.name == 'nt' else 'clear')
    
def Compare_score(user_score, computer_score):
    if user_score == computer_score:
        return "Draw"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack"
    elif user_score == 0:
        return "Win with a Blackjack"
    elif user_score > 21:
        return "You went over. You lose"
    elif computer_score > 21:
        return "Opponent went over. You win"
    elif user_score > computer_score:   
        return "You win"
    else:
        return "You lose"
    
def play_game():
    user_cards = []
    computer_cards = []
    game_over = False
    computer_score = 0
    user_score = 0

    def deal_card():
        cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
        card = random.choice(cards)
        return card
    
    def calculate_score(card):
        if sum(card) == 21 and len(card) == 2:
            return 0    
        if 11 in card and sum(card) > 21:
            card.remove(11)
            card.append(1)
        return sum(card)
    
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"your cards:{user_cards}, current score{user_score}")
        print(f"computer first card:{computer_cards[0]}")
        game_over = False
        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_over = True
        else:
            user_play_more = input("type 'y' to get another card, type 'n' to pass: ")
            if user_play_more == "y":
                user_cards.append(deal_card())
            else:
                game_over = True
                
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)
    print(f"\n user final hand:{user_cards}, final score:{user_score}")
    print(f"computer final hand:{computer_cards}, final score:{computer_score}")
    print(Compare_score(user_score, computer_score))
        
while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    clear()
    play_game()