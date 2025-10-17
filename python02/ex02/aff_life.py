import seaborn as sns
import numpy as np
from load_csv import load
import math
import matplotlib.pyplot as plt

def multiple(value):
	if (value[len(value) - 1].upper() == 'B'):
		return int(float(value[:-1]) * 1000000000)
	if (value[len(value) - 1].upper() == 'M'):
		return int(float(value[:-1]) * 1000000)
	if (value[len(value) - 1].upper() == 'K'):
		return int(float(value[:-1]) * 1000)
	return float(value[:-1])

def format(x, pos):
	if (x >= 1000000000):
		return f'{int(x*1e-9)}B'
	if (x >= 1000000):
		return f'{int(x*1e-6)}M'
	if (x >= 1000):
		return f'{int(x*1e-3)}K'
	return f'{int(x)}'

def round(valeur):
    if valeur == 0:
        return 0
    
    # Trouver la puissance de 10 la plus élevée inférieure ou égale à la valeur
    ordre = 10 ** (int(math.log10(valeur)))
    
    # Tronquer la valeur à cette unité (arrondi vers le bas)
    valeur_tronquee = (valeur // ordre) * ordre
    return valeur_tronquee

def aff_life():
	max_year = 2050

	# Load la data et choix des pays
	country_1 = 'France'
	country_2 = 'Belgium'
	color_country1 = 'green'
	color_country2 = 'blue'
	fmri = load("population_total.csv")
	df_c1 = fmri[fmri['country'] == country_1]
	df_c2 = fmri[fmri['country'] == country_2]

	plt.gca().yaxis.set_major_formatter(format)

	# Creation des courbes et affichage
	c1 = [multiple(value) for value in tuple(df_c1.iloc[0])[1:]]
	c2 = [multiple(value) for value in tuple(df_c2.iloc[0])[1:]]
	
	plt.plot(tuple(df_c2)[1:][:max_year - 1800], tuple(c2)[:max_year - 1800], color=color_country2)
	plt.plot(tuple(df_c1)[1:][:max_year - 1800], tuple(c1)[:max_year - 1800], color=color_country1)
	
	# Mise en page
	plt.ylabel('Population')
	plt.xlabel('Year')
	plt.title('Population Projections', fontsize = 10)
	plt.xticks(np.arange(0, max_year - 1800 + 1, step=40))
	plt.autoscale(axis='y')
	ultramax = max([max(c1), max(c2)])
	plt.yticks(np.arange(0, ultramax + 1, step=round(ultramax) / 3))
	print(df_c1[1:])
	plt.legend([country_2, country_1], loc="lower right")
	#plt.plot(tuple(df_c1)[1:], tuple(c1))
	#plt.autoscale(enable=True, axis='both', tight=False)
	# plt.FontSize = 16
	plt.show()

aff_life()