from S1E9 import Character


class Baratheon(Character):
	"""Representing the Baratheon family."""
	
	def __init__(self, first_name, is_alive=True):
		super().__init__(first_name, is_alive)
		self.family_name = 'Baratheon'
		self.eyes = 'brown'
		self.hairs = 'dark'
	
	def die(self):
		"""Methode die change is_alive to false"""
		self.is_alive = False
	
	def __str__(self):
		"""Description simple et lisible"""
		return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"
	
	def __repr__(self):
		"""Description plus complexe que str destinée aux développeurs"""
		return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"


class Lannister(Character):
	"""Representing the Lannister family."""
	def __init__(self, first_name, is_alive=True):
		super().__init__(first_name, is_alive)
		self.family_name = 'Lannister'
		self.eyes = 'blue'
		self.hairs = 'light'

	def die(self):
		"""Methode die change is_alive to false"""
		self.is_alive = False
	
	def __str__(self):
		"""Description simple et lisible"""
		return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"
	
	def __repr__(self):
		"""Description plus complexe que str destinée aux développeurs"""
		return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

	def create_lannister(first_name, is_alive=True):
		"""Create a new Lannister"""
		return Lannister(first_name, is_alive)
