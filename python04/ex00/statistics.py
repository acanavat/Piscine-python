def median(numbers):
	return numbers[int(len(numbers) / 2)]

def mean(numbers):
	return (sum(numbers) / len(numbers))

def variance(numbers):
	gap = [number - mean(numbers) for number in numbers]
	square = sum(x**2 for x in gap)
	return(square / (len(numbers)))

def std(numbers):
	return pow(variance(numbers), 0.5)

def quartile(numbers):
	return [float(numbers[int(len(numbers) / 4)]), float(numbers[int(len(numbers) - (len(numbers) / 4))])]

def ft_statistics(*args: any, **kwargs: any) -> None:
	try:
		numbers = sorted(args)
		cmd = kwargs
		for key, value in cmd.items():
			if len(numbers) == 0:
				print('ERROR')
				continue
			if value == 'median':
				print(f'median: {median(numbers)}')
			if value == 'mean':
				print(f'mean: {mean(numbers)}')
			if value == 'quartile':
				print(f'quartile: {quartile(numbers)}')
			if value == 'std':
				print(f'std: {std(numbers)}')
			if value == 'var':
				print(f'var: {variance(numbers)}')
	except Exception as e:
		print(f"{type(e).__name__} : {e}")
