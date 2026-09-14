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
    from .gui import PotentialFlowGUI, main as run_gui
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
        "run_gui"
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