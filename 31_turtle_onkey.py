                    # Move the Turtle with keyboard (space)

from turtle import Turtle, Screen

cajo = Turtle()
screen = Screen()

def move_forwards():
    cajo.forward(10)


screen.listen()
screen.onkey(move_forwards, "space")                        # faz com que a turtle se mova em frente com a tecl space
screen.exitonclick()