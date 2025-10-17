from S1E7 import Lannister, Baratheon

class King(Baratheon, Lannister):
	"""Representing the King."""
	def __init__(self, first_name, is_alive=True):
		super().__init__(first_name, is_alive)
	
	def die(self):
		"""Methode die change is_alive to false"""
		self.is_alive = False

	def set_eyes(self, colors=str):
		"""Method to change eye color"""
		self.eyes = colors
	def set_hairs(self, colors=str):
		"""Method for changing hair color"""
		self.hairs = colors
	def get_eyes(self):
		"""Method that returns the eye color"""
		return self.eyes
	def get_hairs(self):
		"""Method that returns the hair color"""
		return self.hairs