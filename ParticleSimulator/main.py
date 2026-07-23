import numpy as np

from models.particle import Particle
from models.box import Box

box = Box(
    length = 10,
    height = 10
)

particles = [
    Particle(
        id="P1",
        position=np.array([0, 0]),
        velocity=np.array([1,1]),
        mass=1
    ),
    Particle(
        id="P2",
        position=np.array([-1, 0]),
        velocity=np.array([0,1]),
        mass=1
    ),
]

dt = 0.1

for step in range(100):
    for particle in particles:
        particle.move(dt)
        if box.is_outside(particle):
            box.reflect(particle)
    print(f"step {step}")

    for particle in particles:
        print(
            particle.id,
            particle.position,
            particle.velocity
        )