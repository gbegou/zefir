import numpy as np
from numpy.typing import NDArray
from typing import Tuple, TypeAlias, List # pyright: ignore[reportUnusedImport]
import enum

CplxNDArray = NDArray[np.complex128]

class FrameType(enum.Enum):
    CARTESIAN = "Cartesian"
    CYLINDRICAL = "Cylindrical"