import numpy as np

from custom.color import Color, Colors
from custom.direction import Direction
from custom.position import Position

class Laser:
	colors: Colors
	direction: Direction
	position: Position
	
	def __init__(self,
		position: Position,
	    colors: Colors = Colors.all(),
	    direction: Direction = Direction.East,
	):
		self.colors = colors
		self.direction = direction
		self.position = position

	def backward(self):
		match self.direction:
			case Direction.East: self.position.j -= 1
			case Direction.North: self.position.i += 1
			case Direction.West: self.position.j += 1
			case Direction.South: self.position.i -= 1
			case _: raise Exception("invalid direction")
	def forward(self):
		match self.direction:
			case Direction.East: self.position.j += 1
			case Direction.North: self.position.i -= 1
			case Direction.West: self.position.j -= 1
			case Direction.South: self.position.i += 1
			case _: raise Exception("invalid direction")

	def i(self) -> np.uint32:
		return self.position.i
	def j(self) -> np.uint32:
		return self.position.j