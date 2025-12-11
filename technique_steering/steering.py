# technique_steering/steering.py
import numpy as np

def length(v):
    return np.linalg.norm(v)

def normalize(v):
    n = length(v)
    if n == 0:
        return v
    return v / n

def clamp(v, max_val):
    n = length(v)
    if n > max_val:
        return v / n * max_val
    return v

class Agent:
    def __init__(self, x, y, max_speed=2.0, max_force=0.15):
        self.pos = np.array([x, y], dtype=float)
        self.vel = np.array([0.0, 0.0], dtype=float)
        self.acc = np.array([0.0, 0.0], dtype=float)
        self.max_speed = max_speed
        self.max_force = max_force

    def apply_force(self, force):
        self.acc += force

    def update(self):
        self.vel += self.acc
        self.vel = clamp(self.vel, self.max_speed)
        self.pos += self.vel
        self.acc *= 0.0

    def seek(self, target):
        desired = np.array(target) - self.pos
        if length(desired) == 0:
            return np.array([0.0, 0.0])
        desired = normalize(desired) * self.max_speed
        steer = desired - self.vel
        return clamp(steer, self.max_force)

    def flee(self, target):
        desired = self.pos - np.array(target)
        if length(desired) == 0:
            return np.array([0.0, 0.0])
        desired = normalize(desired) * self.max_speed
        steer = desired - self.vel
        return clamp(steer, self.max_force)

    def wander(self, wander_radius=30, wander_distance=50, jitter=10):
        # Random small displacement to a circle in front of agent
        theta = np.random.uniform(0, 2*np.pi)
        target = np.array([np.cos(theta), np.sin(theta)]) * wander_radius
        # projection of forward direction
        forward = normalize(self.vel) if length(self.vel) > 0.001 else np.array([1.0, 0.0])
        wander_center = self.pos + forward * wander_distance
        world_target = wander_center + target
        return self.seek(world_target)
