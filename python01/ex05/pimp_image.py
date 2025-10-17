from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

def ft_invert(array) -> list:
	invert_img = []
	for row in array:
		invert_row = []
		for rgb in row:
			invert_row.append([abs(rgb[0] - 255), abs(rgb[1] - 255), abs(rgb[2] - 255)])
		invert_img.append(invert_row)
	return(invert_img)

def ft_red(array) -> list:
	red_img = []
	for row in array:
		red_row = []
		for rgb in row:
			red_row.append([rgb[0], 0, 0])
		red_img.append(red_row)
	return(red_img)

def ft_green(array) -> list:
	green_img = []
	for row in array:
		green_row = []
		for rgb in row:
			green_row.append([0, rgb[1], 0])
		green_img.append(green_row)
	return(green_img)

def ft_blue(array) -> list:
	blue_img = []
	for row in array:
		blue_row = []
		for rgb in row:
			blue_row.append([0, 0, rgb[2]])
		blue_img.append(blue_row)
	return(blue_img)

def ft_grey(array) -> list:
	grey_img = []
	grey = []
	weights = np.array([0.299, 0.587, 0.114])
	for row in array:
		grey_row = []
		for rgb in row:
			grey_value = np.dot(rgb, weights)
			grey_row.append(grey_value)
		grey_img.append(grey_row)
	return grey_img

def main():
	img = ft_load("animal.jpeg")
	# invert_img = ft_invert(img)
	# red_img = ft_red(img)
	# green_img = ft_green(img)
	blue_img = ft_blue(img)

	test = ft_grey(img)
	plt.imshow(blue_img)
	plt.show()
if __name__ == "__main__":
	main()