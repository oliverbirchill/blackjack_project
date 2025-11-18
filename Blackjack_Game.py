import random
import art

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def blackjack():
    play_again = True
    would_like_to_play = input("Would you like to play a game of blackjack? y/n: ").lower()

    if would_like_to_play == "y":
        while play_again:
            user_cards = []
            computer_cards = []
            another_card = True

            for i in range(2):
                user_cards.append(deal_card())
                computer_cards.append(deal_card())

            print(art.logo)

            while another_card == True:
                print(f"\tYour cards: {user_cards}, current score: {calculate_score(user_cards)}")
                print(f"\tThe computer's first card is {computer_cards[0]}")
                if calculate_score(computer_cards) == 0 or calculate_score(user_cards) == 0:
                    another_card = False
                elif calculate_score(user_cards) > 21:
                    another_card = False
                else:
                    choice = input("Would you like another card? ")
                    if choice != "y":
                        another_card = False
                    else:
                        user_cards.append(deal_card())
            while calculate_score(computer_cards) < 17:
                computer_cards.append(deal_card())

            print(f"\tYour final hand: {user_cards}, final score: {calculate_score(user_cards)}")
            print(f"\tComputer's final hand: {computer_cards}, final score: {calculate_score(computer_cards)}")

            #winning logic
            if calculate_score(user_cards) == calculate_score(computer_cards):
                    print("It's a draw!")
            elif calculate_score(user_cards) > 21:
                print("You went over you silly cow! You lose 😭")
            elif calculate_score(computer_cards) > 21:
                print("Computer went over! You win!")
            else:
                if calculate_score(user_cards) > calculate_score(computer_cards):
                    print("You win!")
                elif calculate_score(user_cards) < calculate_score(computer_cards):
                    print("You lose!")

            would_like_to_play_again = input("Would you like to play again? y/n: ")
            if would_like_to_play_again == "n":
                play_again = False
    else:
        print("That's a shame :(")

blackjack()