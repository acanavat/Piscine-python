def ft_statistics(*args: any, **kwargs: any) -> None:
	numbers = sorted(args)
	cmd = kwargs
	print(numbers)
	for key, value in cmd.items():
		if value == 'median':
			print(numbers[int(len(numbers) / 2)])
		if value == 'mean':
			print((sum(numbers) / len(numbers)))
		if value == 'quartile':
			print(f'{numbers[int(len(numbers) / 4)]}, {numbers[int(len(numbers) - (len(numbers) / 4))]}')