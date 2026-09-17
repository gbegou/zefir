# pylance: ignore[reportUnusedImport]
from .complex import (
    ComplexPotential,
    FlowMetadata,
    UniformFlow,
    SingularSourceFlow,
    DoubletFlow,
    SingularVortexFlow,
    PowerFlow,
    PotentialSuperposition,
    JoukowskiTransform,
)

# Optional GUI import
try:
    from .gui import PotentialFlowGUI, main
    run_gui = main  # Alias for consistency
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
        "PotentialFlowGUI",
        "run_gui",
        "main"
    ]
except ImportError:
    __all__ = [
        "ComplexPotential",
        "FlowMetadata",
        "UniformFlow",
        "SingularSourceFlow",
        "DoubletFlow",
        "SingularVortexFlow",
        "PowerFlow",
        "PotentialSuperposition",
        "JoukowskiTransform"
    ]