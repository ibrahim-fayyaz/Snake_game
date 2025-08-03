from turtle import Turtle
import os

ALIGNMENT = 'center'
FONT = ('courier', 24, 'normal')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        if not os.path.exists("high_score.txt") or os.stat("high_score.txt").st_size == 0:
             self.highscore = 0
        else:          
            with open("high_score.txt", "r") as file:
                self.highscore = int(file.read())
        self.shape("turtle")
        self.hideturtle()
        self.color("white")
        self.goto(x=0, y=270)
        self.speed(0)
        self.up()
        self.score_update()
        
    def score_update(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highscore}", move=False, align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.score_update()    

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("high_score.txt", "w") as file:
                file.write(str(self.highscore))   
        self.score = 0
        self.score_update()       

    def game_over(self):
        self.goto(x=0, y=0)
        self.write(f"Game Over", move=False, align=ALIGNMENT, font=FONT)

        
        