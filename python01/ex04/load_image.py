from PIL import Image
import numpy as np

def ft_load(path: str) -> list:
	img = Image.open(path)
	if img.mode != "RGB":
		img = img.convert("RGB")
	arr = np.array(img)
	print(f"The shape of image is: {arr.shape}")
	return(arr)
