import numpy as np
import matplotlib.pyplot as plt

from models.particle import Particle
from models.box import Box

fig, ax = plt.subplots()

def root_animation(particle_list:list, box: Box):
    ax.set_xlim(box.left_edge, box.right_edge)
    ax.set_ylim(box.bottom_edge, box.upper_edge)
    ax.set_aspect("equal")
    lines = []
    points = []

    for particle in particle_list:
        line = ax.plot([], [], lw=1, alpha=0.5)
        point = ax.scatter([], [], s=50)
        lines.append(line)
        points.append(point)