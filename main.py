import turtle
import random



screen= turtle.Screen()
screen.bgcolor("light green")
screen.title("Turtle Game")
turtle_list=[]
score= 0
score_writer = turtle.Turtle()
countdown_turtle=turtle.Turtle()
game_over=False



def  score_turtles():
    t = turtle.Turtle()
    t.hideturtle()
    score_writer.penup()
    score_writer.hideturtle()
    height = screen.window_height()
    y = height * 0.4

    score_writer.goto(0, y)
    score_writer.write(arg="Skor", align="center", font=("Arial", 24, "bold"))


grid_size = 12


def make_turtle(x,y):
    def handle_click(x,y):
        global score
        score+=1
        score_writer.clear()
        score_writer.write(arg="Skor:{}".format(score), align="center", font=("Arial", 24, "bold"))





    make=turtle.Turtle()
    make.onclick(handle_click)
    make.penup()
    make.shape("turtle")
    make.shapesize(2,2)
    make.color("blue")
    make.goto(x * grid_size,y*grid_size)
    turtle_list.append(make)


x_cordinates= {-20,-10,0,10,20}
y_cordinates= {20,10,0,-10}



def setup_turtle():
    for x in x_cordinates:
        for y in y_cordinates:
            make_turtle(x, y)

def hide_turtles():
    for t in turtle_list:
        t.hideturtle()

def show_random():
    if not game_over:

        hide_turtles()
        random.choice(turtle_list).showturtle()
        screen.ontimer(show_random, 500)

def countdown(time):
    global game_over

    countdown_turtle.hideturtle()
    countdown_turtle.penup()
    height = screen.window_height()
    y = height * 0.4

    countdown_turtle.goto(0, y-30)

    countdown_turtle.clear()

    if time > 0:
        countdown_turtle.clear()
        countdown_turtle.write(arg="time : {}".format(time), align="center", font=("Arial", 24, "bold"))
        screen.ontimer(lambda :countdown(time-1),1000)
    else:
        game_over=True
        countdown_turtle.clear()
        hide_turtles()
        countdown_turtle.write(arg="Game Over", align="center", font=("Arial", 24, "bold"))











turtle.tracer(0)
setup_turtle()
score_turtles()
hide_turtles()
show_random()
countdown(10)
turtle.tracer(1)











turtle.mainloop()
