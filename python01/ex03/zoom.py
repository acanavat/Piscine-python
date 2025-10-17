from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

def trim(array, x, y, width, height, depth=3):
    return array[y:y+width, x:x+height, :depth]

try:
	rgb  = ft_load("animal.jpeg")
	print(f"{rgb[:1]}")
	img = Image.open("animal.jpeg")
	new_img = trim(rgb, 400, 100, 300, 500, 1)
	print(f"New shape after slicing: {new_img.shape} or {new_img.shape[:2]}")
	#new_img = np.squeeze(new_img)
	plt.imshow(new_img, cmap='gray')
	plt.show()
except FileNotFoundError as e:
	print(f"FileNotFoundError: No such file or directory : {e.filename}")
except PermissionError as e:
	print(f"Permission denied: {e.filename}")
except TypeError as e:
	print(f"TypeError: Invalid shape for image data")
except Exception as e:
	print(f"{type(e).__name__} : {e}")
