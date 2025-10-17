import seaborn as sns
import numpy as np
from load_csv import load
import matplotlib.pyplot as plt

def aff_life():
	country = 'France'

	fmri = load("life_expectancy_years.csv")
	df_france = fmri[fmri['country'] == country]
	# for pays in df_france:
	# 	print(pays)
	print(tuple(df_france.iloc[0])[1:])
	print(tuple(df_france)[1:])
	print(np.arange(1800, 2080 + 1, step=50));
	# try:
	# 	print(fmri['2500'][58])
	# except Exception as e:
	# 	print ("AAHHHHHHHH")
	plt.plot(tuple(df_france)[1:], tuple(df_france.iloc[0])[1:])
	plt.ylabel('Life expectancy')
	plt.xlabel('Year')
	plt.xticks(np.arange(0, 280 + 1, step=40))  # pour mieux voir les années si elles se chevauchent
	plt.tight_layout()
	plt.title(country + ' Life expectancy Projections', fontsize = 10)
	# plt.FontSize = 16
	plt.show()
aff_life()