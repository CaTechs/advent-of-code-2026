from utils import *
from collections import defaultdict


# Transforme la lettre en position numérique
# Facile les calculs de distance
def generateMap():
	path = "roygbv"
	mapPath = dict()
	for i in range(len(path)):
		mapPath[path[i]] = i
	return mapPath

# Prend la position courante et la prochaine lettre
# Rend la prochaine position et la distance parcourue
def jump(currentPos, nextLetter, mapPath):
	nextPos = mapPath[nextLetter]
	distance = nextPos - currentPos

	# Si négatif ou nul, on a cyclé, donc faut arranger le calcul
	if distance <= 0:
		distance = 6 + distance
	return (nextPos, distance)


def day2():
	pos = 0
	distanceTotale = 0
	program = loadFile(2)
	mapPath = generateMap()
	# Et donc on déroule le programme, pas grand chose à dire
	for nextLetter in program:
		nextPos, dist = jump(pos, nextLetter, mapPath)
		pos = nextPos
		distanceTotale += dist
	return distanceTotale

print(day2())

##### Partie 2

# En Français, ce qu'on veut c'est :
# Consommer tout le rouge
# Sauter à la lettre la plus éloignée de rouge qu'on a, normalement le violet v
# Consommer tout le violet, repeat
# Le piège, c'est que va y avoir une lettre manquante dans l'input, chez moi le b

# Je compte le nombre d'occurence de chaque lettre dans le programme, pour faciliter les calculs ensuite
# Vu qu'on veut rearranger le programme, l'ordre des lettres n'a plus d'importance 
def countMap(path, mapPath):
	numberOfLetter = defaultdict(int)
	for l in path:
		pos = mapPath[l]
		numberOfLetter[pos] = numberOfLetter[pos] + 1
	return numberOfLetter



def day2PartieDeux():
	pos = 0
	distanceTotale = 0
	mapPath = generateMap()
	mapCount = countMap(loadFile(2), mapPath)
	
	# On commence en 0, et on parcours 6 fois le nombre de r dans la map
	distanceTotale += 6*mapCount[pos]
	# Et on la retire de la map, vu que utilisée
	mapCount.pop(pos)
	while len(mapCount) > 0:
		# On cherche ensuite la prochaine meilleur position, par défaut c'est celle juste avant
		bestNextPos = (pos - 1) % 6
		# Mais ça peut arriver qu'elle n'existe pas, donc on continue à reculer jusqu'à en trouver une qui existe
		while bestNextPos not in mapCount:
			bestNextPos = (bestNextPos - 1) % 6
		
		# On se déplace jusque là, de la même manière que pour la partie 1
		distToNext = bestNextPos - pos
		if distToNext <= 0:
			distToNext += 6
		pos = bestNextPos
		distanceTotale += distToNext # Pas oublier de compter ce déplacement

		# Et donc on repête cette position autant de fois qu'on l'a, moins un vu qu'il a fallu venir jusqu'ici
		distanceTotale += 6*(mapCount[pos] - 1)
		mapCount.pop(pos) #Retrait de la map pour pas revenir ici
	return distanceTotale

print(day2PartieDeux())





