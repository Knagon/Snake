from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 16, "normal")
FONT_GAME_OVER = ("Courier", 30, "bold")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.goto(0,270)
        self.color("white")
        self.update()


    def update(self):
        self.clear()
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)


    def game_over(self):
        self.goto(0, 0)
        self.color("white")
        self.write(f"GAME OVER", align=ALIGNMENT, font=FONT_GAME_OVER)

    def increase_score(self):
        self.score += 1
        self.update()
