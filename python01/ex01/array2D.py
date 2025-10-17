def slice_me(family: list, start: int, end: int) -> list:
	assert type(family) == list, "Type is not good"
	len_first = len(family[0])
	assert all(len(size) == len_first for size in family), "The lists must be the same size"
	print(f"My shape is : ({len(family)}, {len(family[0])})")
	print(f"My new shape is : ({start}, {end})")
	x = slice(start, end)
	return family[x]
def main():
	try:
		family = [[1.80, 78.4],
		[2.15, 102.7],
		[2.10, 98.5],
		[1.88, 75.2]]
		fam = "cat"
		print(slice_me(family, 0, 2))
		print(slice_me(family, 1, -2))
		print(slice_me(fam, -1, 2))
	except Exception as e:
			print(f"{type(e).__name__} : {e}")

if __name__ == "__main__":
	main()
