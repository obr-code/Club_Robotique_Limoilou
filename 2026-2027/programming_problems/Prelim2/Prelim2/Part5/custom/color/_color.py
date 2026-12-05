import numpy as np


class Color:
	byte: np.uint8

	R_BYTE = np.uint8(0b000001)
	O_BYTE = np.uint8(0b000010)
	J_BYTE = np.uint8(0b000100)
	V_BYTE = np.uint8(0b001000)
	B_BYTE = np.uint8(0b010000)
	M_BYTE = np.uint8(0b100000)

	NO_COLOR_BYTE = np.uint8(0b000000)

	def __init__(self, s: str):
		match s:
			case 'R': self.byte = Color.R_BYTE
			case 'O': self.byte = Color.O_BYTE
			case 'J': self.byte = Color.J_BYTE
			case 'V': self.byte = Color.V_BYTE
			case 'B': self.byte = Color.B_BYTE
			case 'M': self.byte = Color.M_BYTE
			case '': self.byte = Color.NO_COLOR_BYTE
			case _: raise Exception("invalid string")

	def __eq__(self, other):
		if not isinstance(other, Color):
			return NotImplemented
		else:
			self.byte == other.byte

	def __str__(self):
		match self.byte:
			case Color.R_BYTE: return 'R'
			case Color.O_BYTE: return 'O'
			case Color.J_BYTE: return 'J'
			case Color.V_BYTE: return 'V'
			case Color.B_BYTE: return 'B'
			case Color.M_BYTE: return 'M'
			case Color.NO_COLOR_BYTE: return "NO_COLOR"
			case _: raise Exception("unreachable")

	def __format__(self, format_spec):
		return str(self)
	
