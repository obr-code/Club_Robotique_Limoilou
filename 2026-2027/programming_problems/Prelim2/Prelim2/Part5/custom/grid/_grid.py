import numpy as np

from custom.color import Color
from custom.mirror import Mirror, Orientation
from custom.position import Position


class Grid:
	grid: list[list[Mirror | None]]

	def __init__(self, grid: list[list[str]]):
		m = len(grid)
		n = len(grid[0])

		new_grid = [[None for _ in range(n)] for _ in range(m)]
		
		for i in range(m):
			for j in range(n):
				if grid[i][j] != '':
					orientation = None

					on_east_border = j == n-1
					on_north_border = i == 0
					on_west_border = j == 0
					on_south_border = i == m-1

					if not on_east_border and grid[i][j] == grid[i][j+1]: # E
						orientation = Orientation.HORIZONTAL
					elif not (on_east_border or on_north_border) and grid[i][j] == grid[i-1][j+1]: # NE
						orientation = Orientation.FRONTSLASH
					elif not on_north_border and grid[i][j] == grid[i-1][j]: # N
						orientation = Orientation.VERTICAL
					elif not (on_north_border or on_west_border) and grid[i][j] == grid[i-1][j-1]: # NW
						orientation = Orientation.BACKSLASH
					elif not on_west_border and grid[i][j] == grid[i][j-1]: # W
						orientation = Orientation.HORIZONTAL
					elif not (on_west_border or on_south_border) and grid[i][j] == grid[i+1][j-1]: # SW
						orientation = Orientation.FRONTSLASH
					elif not on_south_border and grid[i][j] == grid[i+1][j]: # S
						orientation = Orientation.VERTICAL
					elif not (on_south_border or on_east_border) and grid[i][j] == grid[i+1][j+1]: # SE
						orientation = Orientation.BACKSLASH
					else:
						raise Exception(f"invalid mirror")

					new_grid[i][j] = Mirror(Color(grid[i][j]), orientation)
		self.grid = new_grid

	def get(self, position: Position) -> Mirror | None:
		return self.grid[position.i][position.j]