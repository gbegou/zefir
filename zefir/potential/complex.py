import numpy as np
from ..types import Tuple, CplxNDArray, List, FrameType

InvalidDerivLevel = ValueError

class ComplexPotential:
    def __init__(self):
        pass

    def __call__(
            self,
            z: CplxNDArray,
            deriv:int=0) -> CplxNDArray:
        return 0.*z

    def velocity(
            self, z:CplxNDArray, frame:FrameType=FrameType.CARTESIAN) -> CplxNDArray:
        """Returns the complex velocity

        If the requested frame is the cartesian one, vx +i vy is returned
        if it is cylindrical, vr +i vtheta is returned
        """
        dfdz = self(z, deriv=1)
        if frame == FrameType.CYLINDRICAL:
            dfdz *= np.exp(np.angle(z))
        return np.conjugate(dfdz)


class UniformFlow(ComplexPotential):
    def __init__(self, infinite_velocity:Tuple[float, float]):
        self._vinf: complex = complex(*infinite_velocity)

    def __call__(
            self, z: CplxNDArray, deriv:int=0) -> CplxNDArray:
        if deriv == 0:
            return self._vinf*z
        elif deriv == 1:
            return self._vinf*np.ones(z.shape, dtype=z.dtype)
        else: raise InvalidDerivLevel()

class DoubletFlow(ComplexPotential):
    """A doublet flow defined by its intensity and center such that
    f(z) = K/2pi 1/z

    """
    def __init__(self, intensity:float, center:Tuple[float, float]|complex):
        if isinstance(center, complex):
            self._center = center
        else:
            self._center = complex(*center) # type: ignore
        self._intensity = intensity/(2*np.pi)

    def __call__(
            self, z: CplxNDArray, deriv:int=0) -> CplxNDArray:
        if deriv == 0:
            return self._intensity/(z-self._center)
        elif deriv == 1:
            return -self._intensity/(z-self._center)**2
        else: raise InvalidDerivLevel()

class SingularVortexFlow(ComplexPotential):
    """A doublet flow defined by its intensity and center such that
    f(z) = K/2pi 1/z

    """
    def __init__(self, intensity:float, center:Tuple[float, float]|complex):
        if isinstance(center, complex):
            self._center = center
        else:
            self._center = complex(*center) # type: ignore
        self._intensity = intensity/(2*np.pi)

    def __call__(
            self, z: CplxNDArray, deriv:int=0) -> CplxNDArray:
        if deriv == 0:
            return self._intensity/(z-self._center)
        elif deriv == 1:
            return -self._intensity/(z-self._center)**2
        else: raise InvalidDerivLevel()

class PotentialSuperposition(ComplexPotential):
    def __init__(self, flows: List[ComplexPotential]|None=None):
        self._flows = flows if flows is not None else []

    def append(self, flow:ComplexPotential):
        self._flows.append(flow)

    def __call__(self, z: CplxNDArray, deriv:int=0) -> CplxNDArray:
        out = np.zeros(z.shape, dtype=z.dtype)
        for flow in self._flows:
            out += flow(z, deriv=deriv)
        return out