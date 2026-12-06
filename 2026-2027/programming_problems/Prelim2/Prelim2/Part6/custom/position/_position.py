import math

import custom

class Position:
	x: float
	y: float
	def __init__(self, x: float, y: float):
		self.x = x
		self.y = y
	def __eq__(self, other: Position) -> bool:
		assert isinstance(other, Position)
		return self.x == other.x and self.y == other.y
	def __format__(self):
		return f"({self.x}, {self.y})"
	def __add__(self, other: Position) -> Position:
		return Position(self.x + other.x, self.y + other.y)
	def __sub__(self, other: Position) -> Position:
		return Position(self.x - other.x, self.y - other.y)

	def rad(self) -> custom.Angle:
		return custom.Angle.from_pos(self)