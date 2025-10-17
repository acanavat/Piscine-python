from PIL import Image
import numpy as np

def ft_load(path: str) -> list:
	img = Image.open(path)
	if img.mode != "RGB":
		img = img.convert("RGB")
	arr = np.array(img)
	print(f"The shape of image is: {arr.shape}")
	return(arr)

def main():
	try:
		rgb  = ft_load("mario.jpg")
		print(f"{rgb[:1]}")
		return None
	except Exception as e:
		print(f"{type(e).__name__} : {e}")

if __name__ == "__main__":
	main()