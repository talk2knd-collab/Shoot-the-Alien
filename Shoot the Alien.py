import pgzrun
import random

TITLE="Good shot game"

WIDTH=500
HEIGHT=500

message=""
alien=Actor("alien")
alien.pos=50,50

def draw():
    screen.clear()
    screen.fill("Black")
    alien.draw()
    screen.draw.text(message, center=(400,10), fontsize=30)

def place_alien():
    alien.x=random.randint(50,WIDTH-50)
    alien.y=random.randint(50,HEIGHT-50)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos):
        message = "Good Shot!"
        place_alien()
    else:
        message = "You missed.."

place_alien()
pgzrun.go()






    