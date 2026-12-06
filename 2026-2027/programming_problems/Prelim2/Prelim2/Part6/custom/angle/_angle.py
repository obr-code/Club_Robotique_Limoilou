import math
import custom


class Angle:
	radians: float

	def __init__(self, radians: float):
		self.radians = radians
	def __add__(self, other: Angle) -> Angle:
		assert isinstance(other, Angle)
		return (self.radians + other.radians) % (2.0 * math.pi)
	def __sub__(self, other: Angle) -> Angle:
		assert isinstance(other, Angle)
		return (self.radians - other.radians) % (2.0 * math.pi)
	def __eq__(self, other: Angle) -> bool:
		assert isinstance(other, Angle)
		return self.radians == other.radians
	def __lt__(self, other: Angle) -> bool:
		assert isinstance(other, Angle)
		return self.radians < other.radians
	def __le__(self, other: Angle) -> bool:
		assert isinstance(other, Angle)
		return self.radians <= other.radians
	def __gt__(self, other: Angle) -> bool:
		assert isinstance(other, Angle)
		return self.radians > other.radians
	def __ge__(self, other: Angle) -> bool:
		assert isinstance(other, Angle)
		return self.radians >= other.radians

	@classmethod
	def from_deg(cls, degrees: float) -> 'Angle':
		return cls(math.radians(degrees))
	@classmethod
	def from_rad(cls, radians: float) -> 'Angle':
		return cls(radians)
	@classmethod
	def from_pos(cls, position: custom.Position) -> 'Angle':
		return cls(math.atan2(position.y, position.x))

	def is_between(self, lower: Angle, upper: Angle) -> bool:
		"""
		Return if the angle is in gap lower..upper (counterclockwise).
		"""
		if not isinstance(lower, Angle):
			lower = Angle(lower)
		if not isinstance(upper, Angle):
			upper = Angle(upper)

		if lower <= upper:
			return self >= lower and self <= upper
		else:
			return self >= lower or self <= upper