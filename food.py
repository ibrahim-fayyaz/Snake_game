from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.shapesize(stretch_wid=0.5 , stretch_len=0.5)
        self.up()
        self.refresh_food_location()
        
    def refresh_food_location(self):
        random_x = random.randint(-260, 260)
        random_y = random.randint(-260, 260)
        self.goto(x=random_x,y=random_y)
        self.speed(0)

