import turtle 
turtle.Screen().bgcolor("Aqua")
square=turtle.Turtle()

num_s= 4
length_s= 80
angle= 90.0

for i in range(num_s):
    square.forward(length_s)
    square.right(angle)

turtle.done
