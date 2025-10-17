class calculator:
	def __init__(self, vec):
		self.vec = vec

	def __add__(self, object) -> None:
		self.vec = [number + object for number in self.vec]
		print(self.vec)
	def __mul__(self, object) -> None:
		self.vec = [number * object for number in self.vec]
		print(self.vec)
	def __sub__(self, object) -> None:
		self.vec = [number - object for number in self.vec]
		print(self.vec)
	def __truediv__(self, object) -> None:
		try:
			self.vec = [number / object for number in self.vec]
			print(self.vec)
		except Exception as e:
			print(f"{type(e).__name__} : {e}")