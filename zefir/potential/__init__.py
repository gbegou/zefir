# pylance: ignore[reportUnusedImport]
from .flows import (
    ComplexPotential,
    FlowMetadata,
    UniformFlow,
    SourceFlow,
    DoubletFlow,
    SingularVortexFlow,
    PowerFlow,
    PotentialSuperposition,
)

# Optional GUI import
try:
    from .gui import PotentialFlowGUI, main
    __all__ = [
        "ComplexPotential",
        "FlowMetadata",
        "UniformFlow",
        "SourceFlow",
        "DoubletFlow",
        "SingularVortexFlow",
        "PowerFlow",
        "PotentialSuperposition",
        "PotentialFlowGUI",
        "main"
    ]
except ImportError:
    __all__ = [
        "ComplexPotential",
        "FlowMetadata",
        "UniformFlow",
        "SourceFlow",
        "DoubletFlow",
        "SingularVortexFlow",
        "PowerFlow",
        "PotentialSuperposition"
    ]