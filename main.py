from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

difficulty = screen.textinput("difficulty level", "Chose difficulty (easy/hard): ")

screen.listen()
screen.onkey(snake.up, "Up")  # strzałki
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()

    if difficulty.lower() == "hard":
        s = scoreboard.score
        if s < 10:
            delay = 0.10
        elif s < 20:
            delay = 0.085
        elif s < 30:
            delay = 0.07
        else:
            delay = 0.05
    else:
        delay = 0.10

    time.sleep(delay)
    snake.move()


    if snake.head.distance(food) < 15:
        snake.extend()
        food.refresh()
        scoreboard.increase_score()


    snake.move_to_other_side()

    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()

screen.exitonclick()

