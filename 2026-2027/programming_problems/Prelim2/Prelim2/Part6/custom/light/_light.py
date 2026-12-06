import custom


class Light:
	position: custom.Position
	upper_beam_angle: custom.Angle
	lower_beam_angle: custom.Angle

	def __init__(self, x: float, y: float, direction: float, beam_angle: float):
		self.position = custom.Position(x, y)
		self.upper_beam_angle = custom.Angle.from_rad(direction) + custom.Angle.from_rad(beam_angle/2)
		self.lower_beam_angle = custom.Angle.from_rad(direction) - custom.Angle.from_rad(beam_angle/2)

	def __format__(self):
		return f"""Light(
			{self.position},
			{self.upper_beam_angle},
			{self.lower_beam_angle})
		"""

	def is_shining(self, position: custom.Position) -> bool:
		relative_pos = position - self.position
		if relative_pos == custom.Position(0.0, 0.0):
			return True
		else:
			relative_rad = relative_pos.rad()

			return relative_rad.is_between(
				self.lower_beam_angle, 
				self.upper_beam_angle,
			)
