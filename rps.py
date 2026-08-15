import random

cmp_point = 0
usr_point = 0
items = ("rock", "paper", "scissors")
p_win = False
c_win = False

rules = { 
    "scissors": "rock",
    "paper": "scissors",
    "rock": "paper"
}

history = []
while (cmp_point < 3 and usr_point < 3):
        player = input("Rock, Paper or Scissors (or 'restart')? ").lower()
        
        if (player == "restart"):
            cmp_point = 0
            usr_point = 0
            p_win = False
            c_win = False
            history.clear()
            print("Game has restarted!")
            continue

        if (player not in items):
            print("Choose between Rock, Paper or Scissors!")
            continue

        if (len(history) < 2):
            computer = random.choice(items)
            history.append(player)

        else:
            if (history[-1] == history[-2]): # Same pattern recognition
                computer = rules[history[-1]]

            elif (p_win == True): # Win-Stay, Lose-Change logic
                computer = rules[history[-1]]
                
            else:
                computer = random.choice(items)


        if (rules[player] == computer):
            p_win = False
            c_win = True
            cmp_point += 1
            print(f"{computer} beats {player}!")
            print(f"{usr_point}-{cmp_point} point to AI")

        elif (player == computer):
            print("DRAW!")
            print(f"{usr_point}-{cmp_point}")
            p_win = False
            c_win = False

        else:
            p_win = True
            c_win = False
            usr_point += 1
            print(f"{player} beats {computer}!")
            print(f"{usr_point}-{cmp_point} point to Player")

        history.append(player)    
        if len(history) > 3:
            history.pop(0)

        
if (usr_point == 3):
    print("You Won! 🎊")
else:
    print("Computer Wins! 💻")

