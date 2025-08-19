import pgzrun
from pgzero.builtins import Actor
import random

WIDTH = 800
HEIGHT = 480
TITLE = "Platformer Challenge"

# player
x = WIDTH / 2
y = HEIGHT / 2
player = Actor("player")
player.pos = x, y

# flags
music_on = True
music_playing = True
start = False
exit = False
game_over = False

# mobs
mobs = []
NUM_MOBS = 5  # quantidade de mobs

def create_mobs():
    """Cria mobs em posições aleatórias"""
    for _ in range(NUM_MOBS):
        mob = Actor("mob")
        mob.pos = random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50)
        mob.dx = random.choice([-2, -1, 1, 2])
        mob.dy = random.choice([-2, -1, 1, 2])
        mobs.append(mob)

def draw():
    screen.clear()
    screen.blit("background", (0, 0))
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH/2, HEIGHT/2), fontsize=60, color="red")
        sounds.music_bg.play(-1)
        sounds.music_bg.set_volume(0.5)
        sounds.eep.stop()
        return

    screen.draw.text("Press 'M' to toggle music", (10, 10), color="white" if music_on else "red")
    screen.draw.text("press 'X' to exit", (10, 30), color="white" if start else "red")
    player.draw()
    for mob in mobs:
        mob.draw()

    if start:
        screen.draw.text("Game started", (10, 50), color="white")
    else: 
        screen.draw.text("Press 'S' to start", (10, 50), color="white" if start else "red")

def on_key_down(key):
    global music_on, music_playing, start, exit, game_over
    if key == keys.M:
        music_on = not music_on
        if music_on and not music_playing:
            sounds.eep.play(-1)  
            sounds.eep.set_volume(0.5)
            music_playing = True
        elif not music_on:
            sounds.eep.stop()
            music_playing = False
    if key == keys.S:
        if not start:
            start = True
            create_mobs()
    if key == keys.X:
        exit = True
        quit()

def update():
    global game_over

    if not start or game_over:
        return

    if keyboard.LEFT:
        if player.x > 0:
            player.x -= 5
        else:
            player.x = WIDTH
    if keyboard.RIGHT:
        if player.x < WIDTH:
            player.x += 5
        else:
            player.x = 0
    if keyboard.UP:
        if player.y > 0:
            player.y -= 5
        else:
            player.y = HEIGHT
    if keyboard.DOWN:
        if player.y < HEIGHT:
            player.y += 5
        else:
            player.y = 0

    for mob in mobs:
        mob.x += mob.dx
        mob.y += mob.dy
        if mob.left < 0 or mob.right > WIDTH:
            mob.dx *= -1
        if mob.top < 0 or mob.bottom > HEIGHT:
            mob.dy *= -1
        if player.colliderect(mob):
            game_over = True
pgzrun.go()
