from particle import Particle

class box:
    def __init__(self, length: float, height: float):
        self.length = length
        self.height = height
        self.left_edge = -length/2
        self.right_edge = length/2
        self.upper_edge = height/2
        self.bottom_edge = -height/2
    
    def is_outside(self, particle:Particle):
        x, y = Particle.position

        return(
            x < self.left_edge
            or x > self.right_edge
            or y < self.bottom_edge
            or y > self.upper_edge            
        )

    def reflect(self, particle: Particle):
        # 粒子の大きさは無視する
        x, y = particle.position

        if x < self.left_edge or x > self.right_edge:
            particle.velocity[0] *= -1

        if y < self.bottom_edge or y > self.upper_edge:
            particle.velocity[1] *= -1