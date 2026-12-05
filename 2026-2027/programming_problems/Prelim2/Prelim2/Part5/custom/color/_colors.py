import numpy as np

from custom.color import Color


class Colors:
	byte: np.uint8

	def __init__(self, data: Color | Colors | np.uint8 | str):
		match data:
			case Color(): self.byte = data.byte
			case Colors(): self.byte = data.byte
			case np.uint8(): self.byte = data
			case str():
				byte = np.uint8(0)
				for c in data:
					match c:
						case 'R': byte |= Color.R_BYTE
						case 'O': byte |= Color.O_BYTE
						case 'J': byte |= Color.J_BYTE
						case 'V': byte |= Color.V_BYTE
						case 'B': byte |= Color.B_BYTE
						case 'M': byte |= Color.M_BYTE
						case _: raise Exception("invalid character")
				self.byte = byte

	def __str__(self):
		s = ""
		if self.contains(Color('R')): s += 'R'
		if self.contains(Color('O')): s += 'O'
		if self.contains(Color('J')): s += 'J'
		if self.contains(Color('V')): s += 'V'
		if self.contains(Color('B')): s += 'B'
		if self.contains(Color('M')): s += 'M'
		return s

	def __xor__(self, other: Colors):
		return Colors(self.byte ^ other.byte)

	def __and__(self, other: Colors):
		return Colors(self.byte & other.byte)

	def contains(self, color: Color) -> bool:
		assert isinstance(color, Color)
		return (self.byte & color.byte) == color.byte

	@classmethod
	def all(cls) -> Colors:
		return Colors(np.uint8(0b111111))
	@classmethod
	def none(cls) -> Colors:
		return Colors(np.uint8(0b000000))