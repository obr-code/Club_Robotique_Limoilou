import numpy as np


class Position:
	# class attributes
	i: np.uint32
	j: np.uint32

	def __init__(self, i: np.uint32, j: np.uint32):
		self.i = i
		self.j = j