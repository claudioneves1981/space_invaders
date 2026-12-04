import turtle, time

wn = turtle.Screen()
wn.title("Space Invaders")
wn.bgcolor("black")
wn.setup(600,600)
wn.tracer(0)

player = turtle.Turtle()
player.shape("triangle")
player.color("lime")
player.penup()
player.setheading(90)
player.goto(0, -250)

enemies = []

for row in range(3):
    for col in range(8):
        enemy = turtle.Turtle()
        enemy.shape("square")
        enemy.color("red")
        enemy.penup()
        enemy.goto(-210 + col * 60, 220 - row * 40)
        enemies.append(enemy)

enemy_speed = 3
bullets = []

def shoot():
    bullet = turtle.Turtle()
    bullet.shape("square")
    bullet.shapesize(0.7, 0.15)
    bullet.color("yellow")
    bullet.penup()
    bullet.goto(player.xcor(), player.ycor() + 15)
    bullets.append(bullet)

def move(amount):
    x = player.xcor() + amount
    player.setx(max(-280, min(280, x)))

wn.listen()
wn.onkeypress(lambda: move(-20), "Left")
wn.onkeypress(lambda: move(20), "Right")
wn.onkeypress(shoot, "space")

while enemies:
    wn.update()

    for enemy in enemies:
        enemy.setx(enemy.xcor() + enemy_speed)

    if any(abs(e.xcor()) > 270 for e in enemies):
        enemy_speed *= -1
        for enemy in enemies:
            enemy.sety(enemy.ycor() - 20)

    for bullet in bullets[:]:
        bullet.sety(bullet.ycor() + 10)

        if bullet.ycor() > 300:
            bullet.hideturtle()
            bullets.remove(bullet)
            continue

        for enemy in enemies[:]:
            if bullet.distance(enemy) < 20:
                enemy.hideturtle()
                bullet.hideturtle()
                enemies.remove(enemy)
                bullets.remove(bullet)
                break

    if any(e.ycor() < -230 for e in enemies):
        break

    time.sleep(0.02)

pen = turtle.Turtle()
pen.hideturtle()
pen.color("white")
pen.write("You Win!" if not enemies else "Game Over", align="center", font=("Arial", 24, "normal"))

wn.update()