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
    run_gui = main  # Alias for consistency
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
        "run_gui",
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