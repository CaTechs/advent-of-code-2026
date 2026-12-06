from utils import *
from collections import defaultdict

def connectionMap():
	#Ici, on crée la liste des liens de chaque case
	data = loadFileByLine(6)
	map = defaultdict(list)
	for l in data:
		fro, to = l.split("-")
		to = to.split(",")
		for t in to:
			map[t].append(fro)
			map[fro].append(t)
	return map


def firstLine(map):
	# On va chercher un coin, qui aura donc deux connection
	for lamp in map:
		if len(map[lamp]) == 2:
			corner = lamp
			break
	res = [corner]
	next = map[corner][0] # Je prend arbitrairement un des deux liens comme prochain
	res.append(next)
	while len(map[next]) == 3: # Tant que c'est pas 2, on a pas trouvé l'autre coin
		for link in map[next]:
			if link == res[-2]:
				continue # Ca serait revenir sur nos pas, -1 c'est l'actuel, -2 le précédent
			elif len(map[link]) == 4:
				continue #Si 4 lien, on est plus sur la bordure
			else:
				next = link
				break
		res.append(next)
	return res

def doLine(map, grid):
	lastLeft = grid[-1][0]
	for link in map[lastLeft]:
		# N'est pas l'élément au dessus ou à droite de l'élément qui fait le coin de la grille connue
		# Le len est un cas particulier pour la seconde ligne
		if not link == grid[-1][1] and (len(grid) == 1 or not link == grid[-2][0]): 
			next = link
	newLine = [next]
	current = findNext(map, newLine, grid[-1])
	newLine.append(current)

	 # Si autant de connection que le début de la ligne, on est au bout, on s'arrêtera donc
	while len(map[current]) > len(map[newLine[0]]):
		current = findNext(map, newLine, grid[-1])
		newLine.append(current)
	return newLine

def findNext(map, newLine, lastLine):
	current = newLine[-1]
	upRight = lastLine[len(newLine)]
	for link in map[current]:
		if link in map[upRight] and not link == lastLine[len(newLine) - 1]:
			# On cherche l'élément qui est aussi lié à celui en haut à droite
			# Mais qui n'est pas celui actuellement au dessus de nous
			return link

def makeGrid():
	grid = []
	map = connectionMap()
	grid.append(firstLine(map)) 
	grid.append(doLine(map, grid))
	while len(map[grid[-1][0]]) == 3:
		grid.append(doLine(map, grid))
	return grid

def day6():
	grid = makeGrid()
	# Et on prend donc le point central
	return grid[len(grid) // 2][len(grid[0]) // 2]

print(day6())



def find2026(grid):
	# Recharche de la position de 2026
	for y in rLen(grid):
		for x in rLen(grid[y]):
			if grid[y][x] == "2026":
				return (x, y)

def findCoordDeltas(grid, pos):
	# Ici, on cherche les positions de 1 2 et 3
	# Et on prend la différence avec la position de 2026
	xPos, yPos = pos
	deltas = dict()
	for y in rLen(grid):
		for x in rLen(grid[y]):
			val = int(grid[y][x])
			if val <= 3:
				deltas[val] = (xPos - x, yPos - y)
				if len(deltas) == 3:
					return deltas

def calcCoord(deltas):
	# Un peu complexe à expliquer
	# On sait qu'il existe une unique coordonnée réel, et connait la distance de 2026 par rapport à 1, 2 et 3
	# Pour chaque point connu, y'a 4 possibilités : + en X + en Y, -X +Y, +X -Y et -X -Y
	# Et donc une seule de ces possibilités sera cohérente avec les trois points connus
	# On calcule donc les 4, et on cherche celle qu'on retrouve dans les 3
	mapCoord = dict()
	mapCoord[1] = (47, 30)
	mapCoord[2] = (29, 59)
	mapCoord[3] = (56, 35)
	resSet = set()
	for i in deltas:
		localSet = set()
		offX, offY = deltas[i]
		coordX, coordY = mapCoord[i]
		for yDir in [-1, 1]: # -Y et +Y
			for xDir in [-1, 1]: # -X et +X
				localSet.add((coordX + offX*xDir, coordY + offY*yDir))
		if len(resSet) == 0:
			# Premier point, on les garde tous
			resSet = localSet
		else:
			# On garde que ceux qui sont dans les deux
			resSet &= localSet
	# Et je renvoie ce qui est normalement le seul point
	return list(resSet)[0]


def day6PartTwo():
	grid = makeGrid()
	pos2026 = find2026(grid)
	deltas = findCoordDeltas(grid, pos2026)
	return calcCoord(deltas)

print(day6PartTwo())