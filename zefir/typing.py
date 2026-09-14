"""Type definitions and enumerations for ZEFIR.

This module provides type aliases and enumerations used throughout the ZEFIR package,
including parameter types for metadata and frame coordinate systems.
"""

import numpy as np
from numpy.typing import NDArray
from typing import Tuple, TypeAlias, List
import enum

# Type aliases
CplxNDArray: TypeAlias = NDArray[np.complex128]

class FrameType(enum.Enum):
    """Coordinate frame types for flow representation."""
    CARTESIAN = "Cartesian"
    CYLINDRICAL = "Cylindrical"

class ParamType(enum.Enum):
    """Parameter types for automatic GUI generation.
    
    These enums replace magic strings in flow metadata to provide type safety
    and better IDE support.
    
    Attributes:
        FLOAT: Single floating-point value
        VECTOR2: Two-dimensional vector (x, y)
    """
    FLOAT = "float"
    VECTOR2 = "vector2"
    # Future types can be added here:
    # INT = "int"
    # VECTOR3 = "vector3"
    # MATRIX2X2 = "matrix2x2"