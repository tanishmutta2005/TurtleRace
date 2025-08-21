import random
import turtle as t


screen = t.Screen()
screen.setup(500, 400)
is_race_on = False
bet = screen.textinput("Predict", "Which Color wins ? 'red/blue/green/purple/orange' ")
tim = t.Turtle(shape="turtle")
tim.color("green")
tom = t.Turtle(shape="turtle")
tom.color("purple")
tam = t.Turtle(shape="turtle")
tam.color("red")
tab = t.Turtle(shape="turtle")
tab.color("blue")
tum = t.Turtle(shape="turtle")
tum.color("orange")

turtle_list = [tim, tam, tom, tab, tum]

for turtle in turtle_list:
    turtle.penup()

tab.setposition(-240, 0)
tim.setposition(-240, 30)
tom.setposition(-240, 60)
tam.setposition(-240, -30)
tum.setposition(-240, -60)


if bet:
    is_race_on = True

while is_race_on:
    for turtle in turtle_list:
        if turtle.xcor() > 230:
            is_race_on = False
            print(f"{turtle.pencolor().title()} wins the race !")
            winning_turtle = turtle.pencolor()
            if winning_turtle == bet:
                print(f"You won ! Your bet was on {winning_turtle.title()}.")
            else:
                print(f"You lost ! Your bet was on  {bet.title()}.")
        distance = random.randint(0, 10)
        turtle.fd(distance)

screen.exitonclick()
