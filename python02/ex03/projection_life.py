from load_csv import load
import matplotlib.pyplot as plt
import numpy as np

def projection_life():
	color = 'purple'
	year = 1900
	life_expectancy = load('life_expectancy_years.csv')
	inflation = load('income_per_person_gdppercapita_ppp_inflation_adjusted.csv')
	assert 1800 <= year <= 2050, 'Invalid date, please choose a date between 1800 and 2050﻿'
	plt.scatter(tuple(inflation[f'{year}'][1:]), tuple(life_expectancy[f'{year}'][1:]), color=color)
	plt.xscale('log')
	plt.xticks([300, 1000, 10000], ['300', '1k', '10k'])

	plt.title(f"{year}", fontsize = 10)
	plt.xlabel('Gross domestic product')
	plt.ylabel('Life Expectancy')
	plt.show()
def main():
	try:
		projection_life()
	except Exception as e:
		print(f"{type(e).__name__} : {e}")


if __name__ == '__main__':
    main()