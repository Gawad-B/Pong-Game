from turtle import Turtle
SCORE = 0


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = SCORE

    def scoreboard(self, position):
        self.ht()
        self.penup()
        self.write(self.score, align='center', font=('Courier', 50, 'normal'))
        self.color("white")
        self.speed("fastest")
        self.goto(position)

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER.", move=False, align="center", font=("Arial", 24, "normal"))

    def score_update(self):
        self.score += 1
        self.clear()
        self.write(self.score, align='center', font=('Courier', 50, 'normal'))