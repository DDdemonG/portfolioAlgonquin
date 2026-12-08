import turtle

screen = turtle.Screen()
screen.title("draw shapes")

STEP = 10

painter = turtle.Turtle()
painter.hideturtle()
painter.speed(5)
painter.pensize(5)
painter.shape('circle')
painter.color('black')
painter.fillcolor('yellow')
painter.penup()


def draw_square(units = 1):
    painter.clear()
    length = units * STEP
    painter.begin_fill()
    painter.goto(-length/2, -length/2)
    painter.pendown()
    for i in range(4):
        painter.forward(length)
        painter.left(90)

    painter.end_fill()
    painter.penup()

def draw_triangle(units = 1):
    painter.clear()
    length = units * STEP
    painter.begin_fill()
    painter.goto(-length/2, -length/2)
    painter.pendown()
    for i in range(3):
        painter.forward(length)
        painter.left(120)

    painter.end_fill()
    painter.penup()

def draw_circle(units = 1):
    painter.clear()
    radius = units * STEP
    painter.begin_fill()
    painter.goto(0, -radius)
    painter.pendown()
    painter.circle(radius)
    painter.end_fill()
    painter.penup()


def draw_square_terminal(units = 1):
    for i in range(units):
        for j in range(units):
            if i == 0 or i == units - 1 or j == 0 or j == units - 1:
                print("■ ", end="")
            else:
                print("  ", end="")
        print()

print("draw shapes!")
print("turtle painting:")
print("draw triangle - T")
print("draw circle - C")
print("draw square - S")
print()
print("terminal painting:")
print("draw Square - TS")
print()
print("to exit - E")


while True:
    choice = input("choose operation:")

    if choice == "E":
        print("Exiting program.")
        break

    if choice not in ["T", "C", "S", "TS"]:
        print("Invalid choice, please try again.")
        continue

    unite_text = input("Enter units (size):")

    if not unite_text.isnumeric():
        print("value invalid")
        continue

    unite = int(unite_text)

    match choice:
        case "T":
            draw_triangle(unite)

        case "C":
            draw_circle(unite)

        case "S":
            draw_square(unite)

        case "TS":
            draw_square_terminal(unite)