from abc import ABC, abstractmethod

class Character(ABC):
	"""Class abstract Character"""
	def __init__(self, first_name, is_alive=True):
		"""Constructor init first_name and is_alive"""
		self.first_name = first_name
		self.is_alive = is_alive
	@abstractmethod
	def die(self):
		"""Method die can change is_alive to False"""
		pass

class Stark(Character):
	"""Class child Stark"""
	def __init__(self, first_name, is_alive=True):
		"""Constructor Stark"""
		super().__init__(first_name, is_alive)
	def die(self):
		"""Methode die change is_alive to false"""
		self.is_alive = False
