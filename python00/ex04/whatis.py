from sys import argv
#as e recupere le message de l'exception
def main():
	try:
		args = argv[1:]
		if not args:
			return
		assert len(args) == 1, "more than one argument is provided"
		num = int(args[0])
		# assert isinstance(int(args[0]), int), "argument is not an integer"
		if ((num % 2) == 0):
			print("I'm Even.")
		else:
			print("I'm Odd.")

	except ValueError:
		print("AssertionError: argument is not an integer")
	except Exception as e:
		print(f"{type(e).__name__} : {e}")

main()