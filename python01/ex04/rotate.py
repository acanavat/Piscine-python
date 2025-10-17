from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
def trim(array, x, y, width, height, depth=3):
    return array[y:y+width, x:x+height, :depth]

def ft_transpose(img) -> list:
	img_transpose = [rgb for rgb in img]
	x = 0
	img_test = []
	for i in range(len(img[0])):
		test = [];
		for line in img:
			test.append(line[x])
			# test = [rgb for rgb in line[x]]
			# img_test.append(test)
		img_test.append(test)
		x += 1
	return img_test

def main():
	img = ft_load("img.jpg")
	print(img.shape)
	img = trim(img, 300, 300, 1000, 1000, 1)
	new_img = ft_transpose(img)
	plt.imshow(new_img)
	plt.show()


if __name__ == "__main__":
	main()