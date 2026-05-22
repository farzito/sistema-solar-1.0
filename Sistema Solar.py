

import turtle
import math
import time


screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Sistema Solar 1.0")
screen.setup(width=800, height=800)
screen.tracer(0)

sun = turtle.Turtle()
sun.shape("circle")
sun.color("yellow")
sun.shapesize(2.5)
sun.penup()

def draw_orbit(radius, color):
    orbit = turtle.Turtle()
    orbit.hideturtle()
    orbit.speed(0)
    orbit.color(color)
    orbit.penup()
    orbit.goto(0, -radius)
    orbit.pendown()
    orbit.circle(radius)

def create_planet(name, color, size, distance, speed):
    planet = turtle.Turtle()
    planet.shape("circle")
    planet.color(color)
    planet.shapesize(size)
    planet.penup()
    
    planet.name = name
    planet.distance = distance
    planet.angle = 0
    planet.speed_step = speed
    return planet


draw_orbit(80, "#444444")
draw_orbit(130, "#8B6508")
draw_orbit(190, "#00008B")
draw_orbit(260, "#8B0000")

mercurio = create_planet("Mercúrio", "gray", 0.5, 80, 0.008)
venus = create_planet("Vênus", "orange", 0.8, 130, 0.006)
terra = create_planet("Terra", "blue", 1.0, 190, 0.004)
marte = create_planet("Marte", "red", 0.7, 260, 0.003)

planets = [mercurio, venus, terra, marte]


text_pen = turtle.Turtle()
text_pen.hideturtle()
text_pen.penup()
text_pen.color("white")


is_paused = False 

def toggle_pause():
    global is_paused 
    is_paused = not is_paused 

screen.listen()
screen.onkeypress(toggle_pause, "space") 

while True:
    
    if not is_paused:
        text_pen.clear() 
        
        for planet in planets:
            x = planet.distance * math.cos(planet.angle)
            y = planet.distance * math.sin(planet.angle)
            planet.goto(x, y)
            
            text_pen.goto(x, y + 15)
            text_pen.write(planet.name, align="center", font=("Arial", 10, "normal"))
            
            planet.angle += planet.speed_step
            

    screen.update() 
    time.sleep(0.01)