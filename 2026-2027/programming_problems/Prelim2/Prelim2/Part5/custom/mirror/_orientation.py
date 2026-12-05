import numpy as np

from enum import Enum

from custom.direction import Direction


class Orientation(Enum):
	BACKSLASH = np.uint8(0) # \
	FRONTSLASH = np.uint8(1) # /
	HORIZONTAL = np.uint8(2) # _
	VERTICAL = np.uint8(3) # |