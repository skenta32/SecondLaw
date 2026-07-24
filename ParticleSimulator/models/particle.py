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

    def calc_kinetic_energy(self) -> float:
        return 0.5 * self.mass * numpy.dot(self.velocity, self.velocity)
    
    def move(self,dt:float):
        next_position = self.position + self.velocity*dt
        self.position = next_position
        return next_position

    def distance(self, target_particle:"Particle"):
        return numpy.linalg.norm(self.position - target_particle.position)
    

class ParticleGroup:
    def __init__(self, particle_list: list[Particle]):
        self.particle_list = particle_list