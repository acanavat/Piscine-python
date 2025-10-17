def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
	assert len(height) == len(weight), "Number of arguments different between height and weight"
	assert len(height) != 0, "Lists must contain at least one element"
	bmi = [x / (y ** 2) for y, x in zip(height, weight)]
	return(bmi)
def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
	limits = [True if lim > limit else False for lim in bmi]
	return limits
def main():
	try:
		height = [2.71, 1.15]
		weight = [165.3, 38.4]
		bmi = give_bmi(height, weight)
		print(bmi)
		print(apply_limit(bmi, 26))
	except TypeError:
		print("TypeError: You must put only int or float in list")
	except Exception as e:
			print(f"{type(e).__name__} : {e}")

if __name__ == "__main__":
	main()