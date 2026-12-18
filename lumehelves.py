import turtle

def loe_kasud(failinimi):
    kasud = []
    with open(failinimi, "r", encoding="utf-8") as fail:
        for rida in fail:
            rida = rida.strip()
            if not rida or rida.startswith("#"):
                continue
            osad = rida.split(",")
            if len(osad) == 2:
                kasud.append((osad[0].strip().lower(), int(osad[1].strip())))
    return kasud


def joonista_kask(kilpkonn, kask, arv):
    if kask == "otse":
        kilpkonn.forward(arv)
    elif kask == "tagasi":
        kilpkonn.backward(arv)
    elif kask == "parem":
        kilpkonn.right(arv)
    elif kask == "vasak":
        kilpkonn.left(arv)
    elif kask == "pliiats_ules":
        kilpkonn.penup()
    elif kask == "pliiats_alla":
        kilpkonn.pendown()
    else:
        print("Tundmatu käsk:", kask)


aken = turtle.Screen()
aken.title("Minu sakiline lumehelves")
aken.bgcolor("#101b35")
aken.setup(width=800, height=800)

t = turtle.Turtle()
t.speed(0)
t.pensize(3)
t.color("#b9f4ff")

kasud = loe_kasud("lumehelbe_kasud.txt")

for i in range(6):
    for kask, arv in kasud:
        joonista_kask(t, kask, arv)
    t.right(60)

t.penup()
t.goto(0, 0)
t.dot(16, "#ffffff")
t.hideturtle()
turtle.done()
