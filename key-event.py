import pgzrun, random, pyautogui
print(pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
Bee=Actor("bee.png")
Flower=Actor("flower.png")
Bee.pos=random.randint(0, WIDTH-50), random.randint(0, HEIGHT-50)
Flower.pos=random.randint(0, WIDTH-50), random.randint(0, HEIGHT-50)
def draw():
    screen.fill("Sky Blue")
    screen.blit("garden.png", (0, 0))
    Bee.draw()
    Flower.draw()

def update():
    if keyboard.left:
        Bee.x-=10
    if keyboard.right:
        Bee.x+=10
    if keyboard.up:
        Bee.y-=10
    if keyboard.down:
        Bee.y+=10

def on_key_down(key):
    print(key)



pgzrun.go()