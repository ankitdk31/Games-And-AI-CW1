# technique_steering/steering_demo.py
import pygame, sys, numpy as np
from steering import Agent
pygame.init()

W,H = 1000, 600
screen = pygame.display.set_mode((W,H))
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 18)

NUM = 12
agents = [Agent(200 + i*30, 300 + (i%3)*10, max_speed=2.5, max_force=0.12) for i in range(NUM)]

mode = "seek"  # modes: seek, flee, wander

def draw_agent(surf, ag):
    x,y = int(ag.pos[0]), int(ag.pos[1])
    pygame.draw.circle(surf, (200,120,50), (x,y), 8)
    # velocity line
    v = ag.vel
    end = (int(x + v[0]*8), int(y + v[1]*8))
    pygame.draw.line(surf, (255,255,100), (x,y), end, 2)

def main():
    global mode
    target = np.array([W/2, H/2])
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_1:
                    mode = "seek"
                if ev.key == pygame.K_2:
                    mode = "flee"
                if ev.key == pygame.K_3:
                    mode = "wander"
                if ev.key == pygame.K_c:
                    # center agents
                    for i, a in enumerate(agents):
                        a.pos = np.array([100 + i*20, H/2])
                        a.vel = np.zeros(2)
            if ev.type == pygame.MOUSEMOTION:
                target = np.array(ev.pos)

        screen.fill((18,18,30))
        # apply behaviours
        for a in agents:
            if mode == "seek":
                f = a.seek(target)
                a.apply_force(f)
            elif mode == "flee":
                f = a.flee(target)
                a.apply_force(f)
            elif mode == "wander":
                f = a.wander()
                a.apply_force(f * 0.7)
            # small damping
            a.apply_force(-0.01 * a.vel)
            a.update()
            # screen wrap
            if a.pos[0] < 0: a.pos[0] = W
            if a.pos[0] > W: a.pos[0] = 0
            if a.pos[1] < 0: a.pos[1] = H
            if a.pos[1] > H: a.pos[1] = 0

        # drawing
        for a in agents:
            draw_agent(screen, a)
        # Draw target
        pygame.draw.circle(screen, (90,200,200), (int(target[0]), int(target[1])), 6)

        info = [
            "Steering Demo: Move mouse = target",
            "Modes: 1=seek  2=flee  3=wander    Press C to re-center agents",
            f"Current mode: {mode}"
        ]
        for i, l in enumerate(info):
            screen.blit(FONT.render(l, True, (230,230,230)), (8, 8 + i*20))

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
