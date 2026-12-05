import numpy as np

from enum import Enum


class Direction(Enum):
	East = np.uint8(0)
	North = np.uint8(1)
	West = np.uint8(2)
	South = np.uint8(3)