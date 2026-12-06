import random

def game():
  choices = {1: "Rock", 2: "Paper", 3: "Scissors"}

  beats = {1:2,1:3,2:1,2:3,3:2,3:1}

  WIN_SCORE = int(input("Set the winig score :"))



    if player == computer:
        print("It's a tie!")
    elif beats[player] == computer:
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score -> Player: {player_score} | Computer: {computer_score}")


    if player_score == WIN_SCORE or computer_score == WIN_SCORE:
        print(f"\nSomeone reached {WIN_SCORE} points. Game over!")
        break
    print("\n=== Final Score ===")
print(f"Player: {player_score}")
print(f"Computer: {computer_score}")

if player_score > computer_score:
    print("You are the overall winner!")
elif computer_score > player_score:
    print("Computer is the overall winner!")
else:
    print("Overall result: Tie!")


    with open("score.txt") as f:
      score=f.read()
      if(score != ""):
        score=score

  with open("score.txt","w") as f :
    f.write(score)

    
game()