class calculator:
	def dotproduct(V1: list[float], V2: list[float]) -> None:
		product = 0
		for v1_number, v2_number in zip(V1, V2):
				product += v1_number * v2_number
		print(f"Dot product is: {product}")
	def add_vec(V1: list[float], V2: list[float]) -> None:
		vector = [float(v1_number + v2_number) for v1_number, v2_number in zip(V1, V2)]
		print(f"Add Vector is : {vector}")
	def sous_vec(V1: list[float], V2: list[float]) -> None:
		vector = [float(v1_number - v2_number) for v1_number, v2_number in zip(V1, V2)]
		print(f"Sous Vector is: {vector}")