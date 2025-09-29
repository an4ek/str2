import turtle
import random


def draw_triangle(t, points, color):
    t.fillcolor(color)
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.begin_fill()
    t.goto(points[1])
    t.goto(points[2])
    t.goto(points[0])
    t.end_fill()


def get_mid(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)


def fractal_mountain(t, points, depth):
    if depth == 0:
        avg_y = (points[0][1] + points[1][1] + points[2][1]) / 3

        relief_factor = random.uniform(0.9, 1.1)
        adjusted_y = avg_y * relief_factor

        if adjusted_y > 120:  # Снежные вершины
            color = "white"
        elif adjusted_y > 80:  # Скалистые участки
            color = "darkgray"
        elif adjusted_y > 40:  # Горные склоны
            color = "gray"
        elif adjusted_y > 0:  # Предгорья
            color = "lightgray"
        else:  # Основание
            color = "dimgray"

        draw_triangle(t, points, color)
    else:
        mid1 = get_mid(points[0], points[1])
        mid2 = get_mid(points[1], points[2])
        mid3 = get_mid(points[2], points[0])

        if depth > 1:
            mid1 = (mid1[0], mid1[1] + random.uniform(-5, 10))
            mid2 = (mid2[0], mid2[1] + random.uniform(-5, 10))
            mid3 = (mid3[0], mid3[1] + random.uniform(-5, 10))

        fractal_mountain(t, [points[0], mid1, mid3], depth - 1)
        fractal_mountain(t, [points[1], mid1, mid2], depth - 1)
        fractal_mountain(t, [points[2], mid2, mid3], depth - 1)
        fractal_mountain(t, [mid1, mid2, mid3], depth - 1)


def draw_mountain_range(t):
    base_points = [(-400, -200), (400, -200), (0, 250)]
    fractal_mountain(t, base_points, depth=5)


def main():
    screen = turtle.Screen()
    screen.setup(800, 600)
    screen.bgcolor("lightblue")

    t = turtle.Turtle()
    t.speed(0)
    t.pensize(1)

    t.penup()
    t.goto(-400, -200)
    t.pendown()

    draw_mountain_range(t)

    t.hideturtle()
    screen.exitonclick()


if __name__ == "__main__":
    main()