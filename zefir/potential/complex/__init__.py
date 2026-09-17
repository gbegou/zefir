"""
Subpackage containing individual flow implementations.
"""

from .base import ComplexPotential, FlowMetadata
from .uniform import UniformFlow
from .source import SingularSourceFlow
from .doublet import DoubletFlow
from .vortex import SingularVortexFlow
from .power import PowerFlow
from .superposition import PotentialSuperposition
from .joukowski import JoukowskiTransform

__all__ = [
    "ComplexPotential",
    "FlowMetadata",
    "UniformFlow",
    "SingularSourceFlow",
    "DoubletFlow",
    "SingularVortexFlow",
    "PowerFlow",
    "PotentialSuperposition",
    "JoukowskiTransform",
]