import numpy
import random

class Particle:
    def __init__(
            self,
            id: str, 
            position: numpy.ndarray, 
            velocity: numpy.ndarray, 
            mass: float,):
        self.id = id
        self.position = position
        self.position_history = [self.position]
        self.velocity = velocity
        self.mass = mass

    def calc_kinetic_energy(self) -> float:
        return 0.5 * self.mass * numpy.dot(self.velocity, self.velocity)
    
    def move(self,dt:float):
        next_position = self.position + self.velocity*dt
        self.position = next_position
        self.position_history.append(self.position)
        return next_position

    def distance(self, target_particle:"Particle"):
        return numpy.linalg.norm(self.position - target_particle.position)
    

class ParticleGroup:
    def __init__(self, id:str):
        self.id = id
        self.particle_list = []

    def set_by_list(self, particle_list: list):
        self.particle_list = particle_list

    def add_particle(self, particle:Particle):
        self.particle_list.append(particle)

    def add_by_particle_list(self, add_particle_list: list):
        for partcile in add_particle_list:
            self.particle_list.append(partcile)

    def set_random_particle(self, particle_count:int, box_size: tuple, mass: float):
        for count in range(particle_count):
            velocity = numpy.array([random.random(), random.random()])
            self.particle_list.append(
                Particle(
                    id = f"partcile_{count}",
                    position = numpy.array([
                        random.uniform(0, box_size[0])-box_size[0]/2,
                        random.uniform(0, box_size[1])-box_size[1]/2
                    ]),
                    velocity = velocity/numpy.linalg.norm(velocity),
                    mass = mass
                )
            )
