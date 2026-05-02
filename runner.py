import pgzrun,random,pyautogui
WIDTH,HEIGHT=pyautogui.size()
TITLE="Shooting running game"
print(pyautogui.size())

player=Actor("player.png")
player.pos=50,HEIGHT//2
scaryimages=["reaper.png","doll.png","ghost1.png","ghost2.png"]
enmeys=[]
def create_enemy():
    
def draw():
    screen.blit("spookyocean.png",(0,0))
    player.draw()


def update():
    if keyboard.up:
        player.y-=10
    if keyboard.down:                       
        player.y+=10
    if player.y<0:
        player.y=HEIGHT
    if player.y>HEIGHT:
        player.y=0

pgzrun.go()