from utils import *
from collections import defaultdict
import math


def day1(isPartTwo):
	#Prend l'input, et le transforme en une liste de nombre, découpé par ligne : [57, 57, 55, 57, ...]
	inputList = loadAsIntList(1, "Test")

	#Pour chaque nombre, je veux compter combien de fois il est là
	#J'utilise donc un dictionnaire, qui me permet d'avoir une référence rapide à combien de fois j'ai vu chaque ID
	tracker = defaultdict(int) # Veut dire que la première fois que je demande un ID, on me rend 0 
	# Et je compte donc
	for n in inputList:
		tracker[n] = tracker[n] + 1

	# J'ai compté, je transforme le dictionnaire en pair (Nombre d'occurence de l'ID, ID)
	tupleList = [ (tracker[k], k) for k in tracker ]

	# Je tri cette liste par le nombre d'occurence
	# Selon si partie 1 ou 2, je tri décroissant ou croissant
	tupleList.sort(reverse = not isPartTwo)
	# Je selectionne les 3 IDs de devant, en prenant le deuxième élément des trois première pairs
	threeBest = [ t[1] for t in tupleList[:3]]
	# Et je les multiplie pour donner le résultat
	return math.prod(threeBest)

#Avec les valeurs obtenues sur l'input de test 
print(day1(False)) #186276
print(day1(True))  #193050
