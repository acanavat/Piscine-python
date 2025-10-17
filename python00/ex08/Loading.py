from time import sleep
from tqdm import tqdm


def ft_tqdm(lst: range) -> None:
	ft_list = ["="] * 50
	for i in range(len(ft_list)):
		ft_list[i] = "P"
		print("".join(ft_list))
	sleep(0.1) 

#for elem in tqdm(range(333)):
#	sleep(0.005)

ft_tqdm(range(300))
sleep(0.010)
