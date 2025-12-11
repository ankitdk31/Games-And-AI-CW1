# technique_fsm/fsm_demo.py
import pygame, sys, math, random
from fsm import FSM, State

pygame.init()
W, H = 900, 600
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 18)

# --- Entity classes ---
class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.radius = 10

    def update(self):
        mx, my = pygame.mouse.get_pos()
        self.pos.update(mx, my)

    def draw(self, surf):
        pygame.draw.circle(surf, (50,200,50), (int(self.pos.x), int(self.pos.y)), self.radius)

class Enemy:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.radius = 14
        self.color = (200,50,50)
        self.speed = 1.6
        self.health = 100
        self.patrol_points = [pygame.Vector2(200,150), pygame.Vector2(700,150), pygame.Vector2(700,450), pygame.Vector2(200,450)]
        self.patrol_index = 0
        self.fsm = FSM(self)
        # initial state set in main
        self.state_name = "None"

    def update(self):
        self.fsm.update()

    def draw(self, surf):
        pygame.draw.circle(surf, self.color, (int(self.pos.x), int(self.pos.y)), self.radius)
        # health bar
        pygame.draw.rect(surf, (60,60,60), (self.pos.x-20, self.pos.y-30, 40, 6))
        pygame.draw.rect(surf, (50,200,50), (self.pos.x-20, self.pos.y-30, 40*(self.health/100), 6))
        # state text
        txt = FONT.render(self.state_name, True, (255,255,255))
        surf.blit(txt, (self.pos.x-30, self.pos.y+18))

# --- States ---
class Idle(State):
    def enter(self, e): e.state_name = "Idle"; e.idle_timer = 0
    def execute(self, e):
        e.idle_timer += 1
        # if player close -> chase
        if (player.pos - e.pos).length() < 160:
            e.fsm.change_state(Chase())
        # after a bit -> patrol
        if e.idle_timer > 120:
            e.fsm.change_state(Patrol())

class Patrol(State):
    def enter(self, e): e.state_name = "Patrol"
    def execute(self, e):
        target = e.patrol_points[e.patrol_index]
        dirv = (target - e.pos)
        if dirv.length() > 3:
            e.pos += dirv.normalize() * e.speed
        else:
            e.patrol_index = (e.patrol_index + 1) % len(e.patrol_points)
        if (player.pos - e.pos).length() < 160:
            e.fsm.change_state(Chase())

class Chase(State):
    def enter(self, e): e.state_name = "Chase"; e.chase_timer = 0; e.speed = 2.0
    def execute(self, e):
        e.chase_timer += 1
        dirv = (player.pos - e.pos)
        if dirv.length() > 3:
            e.pos += dirv.normalize() * e.speed
        # if very close -> attack
        if dirv.length() < 35:
            e.fsm.change_state(Attack())
        # if player far -> go back to patrol after timeout
        if dirv.length() > 300 and e.chase_timer > 90:
            e.speed = 1.6
            e.fsm.change_state(Patrol())

class Attack(State):
    def enter(self, e): e.state_name = "Attack"; e.attack_timer = 0
    def execute(self, e):
        e.attack_timer += 1
        # simple simulated attack - reduce health of "player hit" (we simulate recoil)
        if e.attack_timer % 30 == 0:
            # simulate enemy recoil: step back
            e.pos -= (player.pos - e.pos).normalize() * 8
        # if player far -> chase
        if (player.pos - e.pos).length() > 60:
            e.fsm.change_state(Chase())
        # low health -> flee
        if e.health < 30:
            e.fsm.change_state(Flee())

class Flee(State):
    def enter(self, e): e.state_name = "Flee"; e.speed = 2.6
    def execute(self, e):
        dirv = (e.pos - player.pos)
        if dirv.length() > 3:
            e.pos += dirv.normalize() * e.speed
        # after some time or distance, go to patrol
        if (e.pos - player.pos).length() > 300:
            e.speed = 1.6
            e.fsm.change_state(Patrol())

# --- Setup ---
player = Player(W//2, H//2)
enemy = Enemy(120, 120)
enemy.fsm.change_state(Idle())

# helper to draw patrol points
def draw_patrol(surf, enemy):
    for p in enemy.patrol_points:
        pygame.draw.circle(surf, (180,180,60), (int(p.x), int(p.y)), 6)

# Main loop
def main():
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_h:
                    # simulate enemy getting hit by player: reduce health
                    enemy.health = max(0, enemy.health - 20)
                if ev.key == pygame.K_r:
                    enemy.health = 100

        player.update()
        enemy.update()

        screen.fill((30,30,40))
        draw_patrol(screen, enemy)
        player.draw(screen)
        enemy.draw(screen)

        # HUD
        lines = [
            "FSM Demo - Controls: Move mouse = player. Press H to damage enemy (-20), R to reset.",
            "Enemy health: {:.0f}".format(enemy.health)
        ]
        for i, l in enumerate(lines):
            screen.blit(FONT.render(l, True, (220,220,220)), (10, 10 + i*20))

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
