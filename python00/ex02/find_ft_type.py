def all_thing_is_obj(object: any) -> int:
	ft_liste = [
		[list, "List : "],
		[tuple, "Tuple : "],
		[set, "Set : "],
		[dict, "Dict : "],
		[str, f"{object} is in the kitchen : "]
	]

	for i in range(len(ft_liste)):	
		if ft_liste[i][0] == type(object):
			print(ft_liste[i][1], type(object))
			return 42

	print("Type not found")
	return 42
