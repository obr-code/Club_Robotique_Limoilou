import numpy as np

from custom.color import Color, Colors
from custom.direction import Direction
from custom.laser import Laser
from ._orientation import Orientation

class Mirror:
	colors: Colors
	orientation: Orientation

	def __init__(
		self,
		color: Color | np.uint8 | str,
		orientation: Orientation,
	):
		self.orientation = orientation
		if isinstance(color, Color):
			color = color.byte
		match color:
			case 'R' | Color.R_BYTE: self.colors = Colors("MRO")
			case 'O' | Color.O_BYTE: self.colors = Colors("ROJ")
			case 'J' | Color.J_BYTE: self.colors = Colors("OJV")
			case 'V' | Color.V_BYTE: self.colors = Colors("JVB")
			case 'B' | Color.B_BYTE: self.colors = Colors("VBM")
			case 'M' | Color.M_BYTE: self.colors = Colors("BMR")
			case _: raise Exception("invalid color")

	def reflect(self, laser: Laser) -> Laser:
		position = laser.position
		colors = self.colors & laser.colors
		direction: Direction

		match (self.orientation, laser.direction):
			case (Orientation.BACKSLASH, Direction.East): direction = Direction.South
			case (Orientation.BACKSLASH, Direction.North): direction = Direction.West
			case (Orientation.BACKSLASH, Direction.West): direction = Direction.North
			case (Orientation.BACKSLASH, Direction.South): direction = Direction.East
			case (Orientation.FRONTSLASH, Direction.East): direction = Direction.North
			case (Orientation.FRONTSLASH, Direction.North): direction = Direction.East
			case (Orientation.FRONTSLASH, Direction.West): direction = Direction.South
			case (Orientation.FRONTSLASH, Direction.South): direction = Direction.West
			case (Orientation.HORIZONTAL, Direction.East): direction = Direction.West
			case (Orientation.HORIZONTAL, Direction.North): direction = Direction.South
			case (Orientation.HORIZONTAL, Direction.West): direction = Direction.East
			case (Orientation.HORIZONTAL, Direction.South): direction = Direction.North
			case (Orientation.VERTICAL, Direction.East): direction = Direction.West
			case (Orientation.VERTICAL, Direction.North): direction = Direction.South
			case (Orientation.VERTICAL, Direction.West): direction = Direction.East
			case (Orientation.VERTICAL, Direction.South): direction = Direction.North
			case _: raise

		return Laser(
			position,
			colors,
			direction,
		)