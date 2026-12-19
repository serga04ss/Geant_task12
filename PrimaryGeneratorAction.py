import numpy as np
import geant4_pybind as g4


# Первичный генератор: электрон e- с энергией 2 МэВ из заданной точки
class PrimaryGeneratorAction(g4.G4VUserPrimaryGeneratorAction):
    def __init__(self, energy=2.0 * g4.MeV, position=(0.0, 0.0, 0.0)):
        super().__init__()
        self.energy = energy
        self.position = position
        self.gun = g4.G4ParticleGun(1)
        self._initialized = False

    def GeneratePrimaries(self, event: g4.G4Event):
        if not self._initialized:
            ptable = g4.G4ParticleTable.GetParticleTable()
            electron = ptable.FindParticle("e-")
            self.gun.SetParticleDefinition(electron)
            self.gun.SetParticleEnergy(self.energy)
            self.gun.SetParticlePosition(g4.G4ThreeVector(*self.position))
            self._initialized = True

        # Изотропное направление вылета электрона
        cos_theta = np.random.uniform(-1.0, 1.0)
        sin_theta = np.sqrt(1.0 - cos_theta**2)
        phi = np.random.uniform(0.0, 2.0 * np.pi)

        dx = sin_theta * np.cos(phi)
        dy = sin_theta * np.sin(phi)
        dz = cos_theta

        self.gun.SetParticleMomentumDirection(
            g4.G4ThreeVector(float(dx), float(dy), float(dz))
        )
        self.gun.GeneratePrimaryVertex(event)
