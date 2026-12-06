import random

def game():
  choices = {1: "Rock", 2: "Paper", 3: "Scissors"}

  beats = {1:2,1:3,2:1,2:3,3:2,3:1}

  WIN_SCORE = int(input("Set the winig score :"))



    with open("score.txt") as f:
      score=f.read()
      if(score != ""):
        score=score

  with open("score.txt","w") as f :
    f.write(score)

    
game()