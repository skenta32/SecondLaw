import numpy

class Particle:
    def __init__(
            self,
            id: str, 
            position: numpy.ndarray, 
            velocity: numpy.ndarray, 
            mass: float,):
        self.id = id
        self.position = position
        self.velocity = velocity
        self.mass = mass

    def calc_kinetic_energy(self):
        return self.mass*self.velocity^2/2
    
    def move(self,dt:float):
        return self.position + self.velocity*dt

    def distance(self, target_particle:"Particle"):
        return numpy.linalg.norm(self.position - target_particle.position)
    

class ParticleGroup:
    def __init__(self, particle_list: list[Particle]):
        self.particle_list = particle_list