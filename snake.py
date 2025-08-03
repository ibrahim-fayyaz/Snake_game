from turtle import Turtle

STARTING_POSITION = [(0,0),(-20,0),(-40,0)]
MOVE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.snake_segment = []
        self.create_snake()
        self.head = self.snake_segment[0]

    def create_snake(self):    
        for index in STARTING_POSITION:
            self.add_segment(index)
            

    def add_segment(self , index):
        snake = Turtle("square")
        snake.color("red")
        snake.up()
        snake.goto(index)
        self.snake_segment.append(snake)

    def reset(self):
        for segments in self.snake_segment:
            segments.goto(1000,1000)
        self.snake_segment.clear()
        self.create_snake()
        self.head = self.snake_segment[0]

    def move(self):
        for segment_index in range(len(self.snake_segment) - 1, 0, -1):
            new_x = self.snake_segment[segment_index-1].xcor()
            new_y = self.snake_segment[segment_index-1].ycor()
            self.snake_segment[segment_index].goto(new_x,new_y)
        self.head.forward(MOVE)

    def right(self):
       if self.head.heading() != LEFT:
        self.head.setheading(RIGHT)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
        
    def extend(self):
        self.add_segment(self.snake_segment[-1].position())

    def border(self):
        border = Turtle("arrow")
        border.hideturtle()
        border.penup()
        border.color("black")
        border.pensize(3)
        border.goto(-300, -300)
        border.pendown()
        for _ in range(4):
            border.forward(600)
            border.left(90)    

               