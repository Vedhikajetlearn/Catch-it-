import pgzrun, random
WIDTH,HEIGHT=400,400
# TITLE="GRADIENT RECTANGLE"

# def draw():
#     w,h=380,100
#     r=0
#     g=255
#     b=random.randint(0,225)
#     for i in range(20):     
#         box=Rect((0,0),(w,h))
#         box.center=200,200
#         screen.draw.rect(box,(r,g,b))
#         w-=10
#         h+=10
#         r+=10
#         g-=10
# pgzrun.go()

TITLE="GRADIENT CIRCLE"

def draw():
    radius=200
    r=0
    g=255
    b=random.randint(0,225)
    for i in range(10):  
        screen.draw.filled_circle((200,200),radius,(r,g,b))
        radius-=10
        r+=10
        g-=10 
        screen.draw.circle((200,200),radius,(r,g,b))
        radius-=10
        r+=10
        g-=10 
pgzrun.go()