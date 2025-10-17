def is_nan(x):
    return (x != x)
def NULL_not_found(object: any) -> int:
	ft_list = [
		['Nan', f"Cheese: {object} {type(object)}"],
		[None, f"Nothing: {object} {type(object)}"],
		[0, f"Zero: {object} {type(object)}"],
		['', f"Empty: {type(object)}"],
		[False, f"Fake: {object} {type(object)}"]
	]

	for i in range(len(ft_list)):	
		if ft_list[i][0] is object:
			print(ft_list[i][1])
			return 0
		elif is_nan(object):
			print(ft_list[i][1])
			return 0

	print("Type not Found")
	return 1
