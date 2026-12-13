import random

t = turtle.Turtle()
w = turtle.Screen()

t.speed(0)
w.bgcolor("black")

def stars():
    for i in range(5):
        t.fd(10)
        t.right(144)
        
def squares():
    for i in range(4):
        t.fd(2)
        t.right(90)

colors = ["white", "#b3ecff", "#ccccff"]

for i in range(100):
    x = random.randint(-500, 500)
    y = random.randint(-300, 300)
    t.pencolor(colors[i % len(colors)])
    stars()
    t.up()
    t.goto(x, y)
    t.down()

        
for i in range(1500):
    x = random.randint(-500, 500)
    y = random.randint(-300, 300)
    t.color("#101070")
    squares()
    t.up()
    t.goto(x, y)
    t.down()
    
for i in range(500):
    x = random.randint(-500, 500)
    y = random.randint(-300, 300)
    t.color("#b3f0ff")
    squares()
    t.up()
    t.goto(x, y)
    t.down()
    

t.penup()
t.goto(0,0)
t.pendown()
t.pensize(2)

# purple circles
for i in range(6):
    t.pencolor("#8600b2")  
    t.circle(150)
    t.left(60)
    
# blue circles
for i in range(30):
    t.pencolor("#2a55d5")  
    t.circle(120)
    t.left(12)
    
# light blue circles
for i in range(30):
    t.pencolor("#99ebff")  
    t.circle(100)
    t.left(12)

t.penup()
t.goto(0, -170)
t.pendown()



# face
t.penup()
t.goto(0, -220)
t.pendown()
t.color("#3399ff", "black")
t.begin_fill()
t.circle(130)
t.end_fill()

# left eye
t.penup()
t.goto(-53, -110)
t.pendown()
t.color("#3399ff")
t.begin_fill()
t.circle(32)
t.end_fill()

t.penup()
t.goto(-53, -100)
t.pendown()
t.color("#ccf5ff")
t.begin_fill()
t.circle(20)
t.end_fill()

# right eye
t.penup()
t.goto(53, -110)
t.pendown()
t.color("#3399ff")
t.begin_fill()
t.circle(32)
t.end_fill()

t.penup()
t.goto(53, -100)
t.pendown()
t.color("#ccf5ff")
t.begin_fill()
t.circle(20)
t.end_fill()

# mouth
t.penup()
t.goto(65,-165)
t.pendown()
t.color ("#99ebff")
t.right(158)
for i in range(45):
    t.forward(3)
    t.right(1)

t.penup()
t.goto(33, -185)
t.pendown()
t.color("#99ebff")

#tooth
t.right(30)
t.begin_fill()
for i in range(3):
    t.fd(12)
    t.right(120)
t.end_fill()

t.hideturtle()
turtle.done()
