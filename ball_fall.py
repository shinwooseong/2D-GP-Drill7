from pico2d import *
import random

# 완성

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass

class Ball:
    def __init__(self):
        self.x = random.randint(20, 780)
        self.y = 599
        self.speed = random.randint(5,30)
        ball_images = ['ball21x21.png', 'ball41x41.png']
        index = random.randint(0,1)
        self.image = load_image(ball_images[index])


    def update(self):
        self.y -= self.speed
        if self.y <= 62:
            self.y = 62

    def draw(self):
        self.image.draw(self.x, self.y)
        pass



def reset_world():
    global running
    global grass
    global bundle

    running = True;

    grass = Grass()
    bundle = [Ball() for _ in range(20)]


def update_world():
    grass.update()
    for ball in bundle:
        ball.update()
    pass


def render_world():
    clear_canvas()
    grass.draw()
    for ball in bundle:
        ball.draw()

    update_canvas()
    pass



def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False



open_canvas()
reset_world()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)

close_canvas()
